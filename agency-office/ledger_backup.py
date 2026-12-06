"""Explicit local snapshots and isolated restores; never replace the live ledger."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import sqlite3
import tempfile
import time
from contextlib import closing

LIVE=Path.home()/"Library/Application Support/Amo Office/ledger.sqlite"


def checksum(path):
    h=hashlib.sha256()
    with Path(path).open('rb') as stream:
        for block in iter(lambda:stream.read(1024*1024),b''):h.update(block)
    return h.hexdigest()


def snapshot(source,destination):
    source,destination=Path(source).absolute(),Path(destination).absolute()
    if source.is_symlink() or not source.is_file():raise FileNotFoundError('Source must be an existing regular ledger file.')
    if destination.exists() or destination.is_symlink():raise FileExistsError('Destination already exists; nothing was overwritten.')
    if destination.resolve()==LIVE.resolve():raise ValueError('The live ledger is not a restore destination.')
    if not destination.parent.is_dir():raise FileNotFoundError('Create a private destination directory first.')
    fd,name=tempfile.mkstemp(prefix='.amo-ledger-',suffix='.sqlite',dir=destination.parent)
    os.close(fd);temporary=Path(name)
    try:
        with closing(sqlite3.connect(source.as_uri()+'?mode=ro',uri=True)) as original,closing(sqlite3.connect(temporary)) as copy:
            if original.execute('PRAGMA integrity_check').fetchall()!=[('ok',)]:raise ValueError('Source integrity check failed.')
            if not original.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='runs'").fetchone():raise ValueError('Not an Office ledger.')
            deadline=time.monotonic()+15
            def progress(status,remaining,total):
                if time.monotonic()>deadline:raise TimeoutError('Snapshot deadline exceeded; no destination published.')
            original.backup(copy,pages=128,progress=progress,sleep=.05)
            if copy.execute('PRAGMA integrity_check').fetchall()!=[('ok',)]:raise ValueError('Snapshot integrity check failed.')
        os.chmod(temporary,0o600)
        with temporary.open('rb') as stream:os.fsync(stream.fileno())
        digest=checksum(temporary)
        # Atomic publish without replacement, even if a destination appeared meanwhile.
        os.link(temporary,destination)
        durability='directory synced'
        try:
            directory_fd=os.open(destination.parent,os.O_RDONLY)
            try:os.fsync(directory_fd)
            finally:os.close(directory_fd)
        except OSError:durability='directory sync not confirmed'
        return dict(destination=str(destination),sha256=digest,integrity='ok',durability=durability,scope='Office SQLite ledger only')
    finally:
        temporary.unlink(missing_ok=True)


def _cancel_restored_claims(path):
    from work_execution import finish
    from work_timeline import stamp

    reason="Recovery review canceled a claim from the backup; reconcile before starting work."
    updates=[]
    with closing(sqlite3.connect(path)) as conn, conn:
        for run_id,doc in conn.execute("SELECT id,doc FROM runs"):
            run=json.loads(doc)
            if not isinstance(run,dict):
                raise ValueError("Invalid run record in the backup.")
            execution=run.get("execution")
            if execution is None:
                continue
            if not isinstance(execution,dict):
                raise ValueError("Invalid execution record in the backup.")
            if execution.get("state")!="Claimed":
                continue
            claimed=execution.get("claimed_at")
            if (run.get("id")!=run_id or not isinstance(run.get("status"),str)
                or type(run.get("revision")) is not int or not isinstance(run.get("trail"),list)
                or type(claimed) not in (int,float) or not 0<=claimed<=253402300799
                or "timeline" in run and not isinstance(run["timeline"],list)):
                raise ValueError("Invalid held claim in the backup; no review copy published.")
            finish(run,"Canceled",owner_reason=reason)
            run["revision"]+=1
            run["trail"].append(reason)
            try:
                stamp(run,"Recovery review",run["status"],kind="control")
            except (KeyError,TypeError):
                raise ValueError("Invalid history on a held claim; no review copy published.") from None
            updates.append((json.dumps(run),run_id))
        conn.executemany("UPDATE runs SET doc=? WHERE id=?",updates)
    return len(updates)


def restore(source,destination,expected_sha256,*,cancel_held_claims=False):
    if not isinstance(expected_sha256,str) or len(expected_sha256)!=64:
        raise ValueError('Provide the recorded backup SHA-256.')
    source,destination=Path(source).absolute(),Path(destination).absolute()
    if source.is_symlink() or not source.is_file():raise FileNotFoundError('Backup must be an existing regular file.')
    if destination.exists() or destination.is_symlink():raise FileExistsError('Destination already exists; nothing was overwritten.')
    if destination.resolve()==LIVE.resolve():raise ValueError('The live ledger is not a restore destination.')
    # Bind restored data to the exact verified byte stream, never source sidecars.
    with tempfile.TemporaryDirectory(prefix='.amo-restore-',dir=destination.parent) as directory:
        verified=Path(directory)/'verified.sqlite'
        h=hashlib.sha256()
        with source.open('rb') as original,verified.open('xb') as copy:
            os.chmod(verified,0o600)
            for block in iter(lambda:original.read(1024*1024),b''):
                h.update(block);copy.write(block)
        if h.hexdigest()!=expected_sha256:
            raise ValueError('Backup checksum does not match the recorded SHA-256.')
        if not cancel_held_claims:
            return snapshot(verified,destination)
        # All transformations happen in a private staging copy before atomic
        # publication, so malformed data cannot leave a partial review ledger.
        working=Path(directory)/'review.sqlite'
        snapshot(verified,working)
        count=_cancel_restored_claims(working)
        return dict(snapshot(working,destination),canceled_claims=count,restore_mode="cancel_held_claims")


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('operation',choices=['snapshot','restore'])
    parser.add_argument('--source',required=True,type=Path)
    parser.add_argument('--destination',required=True,type=Path)
    parser.add_argument('--sha256',help='Required recorded backup checksum for isolated restore')
    parser.add_argument('--cancel-held-claims',action='store_true',
                        help='On restore only: cancel held executions in the isolated copy')
    args=parser.parse_args()
    if args.cancel_held_claims and args.operation!='restore':
        parser.error('--cancel-held-claims requires restore')
    try:
        result=(snapshot(args.source,args.destination) if args.operation=='snapshot' else
                restore(args.source,args.destination,args.sha256,cancel_held_claims=args.cancel_held_claims))
    except (OSError,ValueError,sqlite3.Error,TimeoutError) as error:
        parser.exit(1,type(error).__name__+': '+str(error)+'\n')
    print(json.dumps(result,indent=2))


if __name__=='__main__':main()
