"""Local operator only: sign one exact pending dispatch after live UI inspection."""
import json,sys,sqlite3
from runner_preview import RUNTIME,private_owner_key
from billing_proof import issue,binding
def main():
 packet=json.load(sys.stdin)
 with sqlite3.connect((RUNTIME/'ledger.sqlite').as_uri()+'?mode=ro',uri=True) as db:
  row=db.execute('SELECT doc FROM omni_task_runs WHERE id=?',(packet['job']['id'],)).fetchone()
 if not row:raise ValueError('Unknown pending run')
 current=json.loads(row[0])
 if current['status']!='Awaiting subscription check' or binding(current)!=binding(packet['job']):raise ValueError('Pending dispatch changed')
 issue(RUNTIME/'proofs',private_owner_key(),current,packet['observed'])
 print('One pending dispatch proof issued')
if __name__=='__main__':main()
