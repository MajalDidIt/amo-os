import hashlib
import importlib
import json
import sqlite3
import tempfile
import subprocess
import sys
from unittest.mock import patch
import unittest
from pathlib import Path
from office import desk
import work_execution


class LedgerBackupTests(unittest.TestCase):
    def setUp(self):
        self.root=Path(self.enterContext(tempfile.TemporaryDirectory()))
        self.source=self.root/'source.sqlite'

    def module(self):
        try:return importlib.import_module('ledger_backup')
        except ModuleNotFoundError:self.fail('Missing ledger snapshot and isolated restore tool')

    def test_roundtrip_preserves_version_links_and_revocation(self):
        worker=desk(dict(action='agent-issue',seat_id='design/worker-1'),self.source)['token']
        run=desk(dict(action='profile-start',design_seat=1,qa_seat=3,name='Mina',profile_role='Designer',brief='Backup rehearsal.'),self.source)
        desk(dict(action='agent-decision',id=run['id'],revision=0,decision='advance',note='Draft ready.',artifact=dict(name='Mina',role='Designer',summary='Drafts interfaces.',next_step='Ask QA.')),self.source,agent_token=worker)
        desk(dict(action='agent-revoke',seat_id='design/worker-1'),self.source)
        before=self.source.read_bytes();tool=self.module();backup=self.root/'backup.sqlite'
        receipt=tool.snapshot(self.source,backup)
        self.assertEqual(self.source.read_bytes(),before)
        self.assertEqual(receipt['sha256'],hashlib.sha256(backup.read_bytes()).hexdigest())
        restored=self.root/'restored.sqlite';tool.restore(backup,restored,receipt['sha256'])
        self.assertEqual(restored.stat().st_mode&0o777,0o600)
        with sqlite3.connect(self.source) as a,sqlite3.connect(restored) as b:
            self.assertEqual(list(a.iterdump()),list(b.iterdump()))
            row=b.execute('SELECT doc FROM runs').fetchone();saved=json.loads(row[0])
            self.assertEqual(saved['timeline'][-1]['artifact_version'],saved['profile_versions'][0]['version'])
        with self.assertRaises(PermissionError):desk(dict(action='agent-inbox'),restored,agent_token=worker)

    def test_refuses_overwrite_missing_source_and_wrong_checksum(self):
        tool=self.module();desk(dict(action='list'),self.source)
        target=self.root/'existing';target.write_text('Keep me')
        with self.assertRaises(FileExistsError):tool.snapshot(self.source,target)
        self.assertEqual(target.read_text(),'Keep me')
        with self.assertRaises(ValueError):tool.restore(self.source,self.root/'wrong.sqlite','0'*64)
        self.assertFalse((self.root/'wrong.sqlite').exists())
        with self.assertRaises(FileNotFoundError):tool.snapshot(self.root/'missing',self.root/'new')
        self.assertFalse((self.root/'missing').exists())

    def test_review_restore_cancels_only_held_claims_and_preserves_backup(self):
        tool=self.module()
        held=desk(dict(action='profile-start',design_seat=1,qa_seat=3,name='Mina',
                       profile_role='Designer',brief='Synthetic draft returned for correction.'),self.source)
        stopped=desk(dict(action='tower-start',section='QA',seat=1,brief='Already finished.'),self.source)
        stopped=desk(dict(action='stop',id=stopped['id'],note='Prior Owner stop.'),self.source)
        draft=dict(number=1,version='review-version',content={'name':'Mina'})
        held['profile_versions']=[draft]
        held['profile_reviews']=[dict(version='review-version',passed=False)]
        work_execution.lease(held,{'operation':'claim'},{'id':'design/worker-1'})
        with sqlite3.connect(self.source) as conn:
            conn.execute('UPDATE runs SET doc=? WHERE id=?',(json.dumps(held),held['id']))
            stored_stopped=conn.execute('SELECT doc FROM runs WHERE id=?',(stopped['id'],)).fetchone()[0]
        backup=self.root/'backup'
        before=tool.snapshot(self.source,backup)['sha256']
        restored=self.root/'copy'
        result=tool.restore(backup,restored,before,cancel_held_claims=True)
        self.assertEqual(result['canceled_claims'],1)
        self.assertEqual(tool.checksum(backup),before)
        with sqlite3.connect(restored) as conn:
            saved=json.loads(conn.execute('SELECT doc FROM runs WHERE id=?',(held['id'],)).fetchone()[0])
            self.assertEqual(conn.execute('SELECT doc FROM runs WHERE id=?',(stopped['id'],)).fetchone()[0],
                             stored_stopped)
            self.assertIsNone(conn.execute("SELECT name FROM sqlite_master WHERE name='agent_keys'").fetchone())
        self.assertEqual((saved['status'],saved['execution']['state']),('Worker','Canceled'))
        self.assertEqual(saved['revision'],held['revision']+1)
        self.assertEqual(saved['profile_versions'],[draft])
        self.assertEqual(saved['profile_reviews'],held['profile_reviews'])
        self.assertNotIn('_claim_digest',saved)
        self.assertEqual(saved['timeline'][-1]['kind'],'control')
        self.assertEqual(saved['timeline'][-1]['actor'],'Recovery review')

    def test_review_restore_refuses_malformed_held_claim_without_publishing(self):
        tool=self.module();desk(dict(action='list'),self.source)
        with sqlite3.connect(self.source) as conn:
            conn.executemany('INSERT INTO runs VALUES (?,?)',[
                ('good',json.dumps({'id':'good','status':'Worker','revision':1,'trail':[],
                                    'execution':{'state':'Claimed','claimed_at':1}})),
                ('bad',json.dumps({'id':'bad','status':'Worker','revision':1,'trail':[],
                                   'execution':{'state':'Claimed'}})),
            ])
        backup=self.root/'backup';digest=tool.snapshot(self.source,backup)['sha256']
        restored=self.root/'copy'
        with self.assertRaisesRegex(ValueError,'held claim'):
            tool.restore(backup,restored,digest,cancel_held_claims=True)
        self.assertFalse(restored.exists())
        self.assertEqual(tool.checksum(backup),digest)

    def test_wal_snapshot_contains_committed_work(self):
        tool=self.module()
        with sqlite3.connect(self.source) as conn:
            conn.execute('PRAGMA journal_mode=WAL');conn.execute('CREATE TABLE runs(id TEXT PRIMARY KEY,doc TEXT)')
            conn.execute('INSERT INTO runs VALUES(?,?)',('wal',json.dumps({'id':'wal','status':'Stopped'})));conn.commit()
            backup=self.root/'wal-backup';tool.snapshot(self.source,backup)
            with sqlite3.connect(backup) as copy:self.assertEqual(copy.execute('SELECT id FROM runs').fetchone()[0],'wal')

    def test_operator_cli_roundtrip_and_existing_destination_failure(self):
        desk(dict(action='list'),self.source)
        script=Path(__file__).with_name('ledger_backup.py')
        backup=self.root/'cli-backup';restored=self.root/'cli-restored'
        def call(operation,source,destination,*extra):
            return subprocess.run([sys.executable,str(script),operation,'--source',str(source),'--destination',str(destination),*extra],capture_output=True,text=True)
        result=call('snapshot',self.source,backup);self.assertEqual(result.returncode,0,result.stderr)
        digest=json.loads(result.stdout)['sha256']
        result=call('restore',backup,restored,'--sha256',digest);self.assertEqual(result.returncode,0,result.stderr)
        self.assertEqual(json.loads(result.stdout)['integrity'],'ok')
        before=restored.read_bytes();result=call('restore',backup,restored,'--sha256',digest)
        self.assertNotEqual(result.returncode,0);self.assertEqual(restored.read_bytes(),before)
        result=call('restore',backup,self.root/'cli-review','--sha256',digest,'--cancel-held-claims')
        self.assertEqual(result.returncode,0,result.stderr)
        self.assertEqual(json.loads(result.stdout)['canceled_claims'],0)

    def test_restore_does_not_consume_unchecksummed_wal_rows(self):
        tool=self.module()
        with sqlite3.connect(self.source) as conn:
            conn.execute('PRAGMA journal_mode=WAL')
            conn.execute('CREATE TABLE runs(id TEXT PRIMARY KEY,doc TEXT)');conn.commit()
            conn.execute('PRAGMA wal_checkpoint(TRUNCATE)')
            digest=hashlib.sha256(self.source.read_bytes()).hexdigest()
            conn.execute('INSERT INTO runs VALUES(?,?)',('later','{}'));conn.commit()
            restored=self.root/'verified-main-only'
            tool.restore(self.source,restored,digest)
            with sqlite3.connect(restored) as copy:self.assertEqual(copy.execute('SELECT count(*) FROM runs').fetchone()[0],0)

    def test_nonoffice_source_fails_without_publishing_or_leaving_staging_files(self):
        tool=self.module()
        with sqlite3.connect(self.source) as conn:conn.execute('CREATE TABLE unrelated(id INTEGER)')
        with self.assertRaisesRegex(ValueError,'Not an Office ledger'):
            tool.snapshot(self.source,self.root/'invalid-copy')
        self.assertFalse((self.root/'invalid-copy').exists())
        self.assertEqual(list(self.root.glob('.amo-ledger-*')),[])

    def test_published_snapshot_reports_directory_sync_uncertainty(self):
        tool=self.module();desk(dict(action='list'),self.source)
        target=self.root/'published'
        with patch.object(tool.os,'fsync',side_effect=[None,OSError('Unavailable directory sync')]):
            receipt=tool.snapshot(self.source,target)
        self.assertTrue(target.is_file())
        self.assertEqual(receipt['durability'],'directory sync not confirmed')
