"""Inert creator rules: configuration never grants credentials or execution."""
import json,re,uuid

MODELS=('codex/gpt-6.1-sol-image','codex/gpt-5.6-sol-image','codex/gpt-5.6-terra-image','codex/gpt-5.6-luna-image',
        'codex/gpt-image-2.5-flare','codex/gpt-image-2.5-sunburst','codex/gpt-image-2.6-sunburst','codex/gpt-image-2')
CAPABILITIES=('image_generation','image_editing','image_qa','storyboarding','video_editing')
SECRET=re.compile(r'(?i)sk-[\w-]{16,}|AIza[\w-]{20,}|Bearer\s+\S+|-----BEGIN|(?:api[_ -]?key|password|token|secret)\s*[:=]')
FIELDS={'name':100,'instructions':2000,'inputs':500,'output':500}

def setup(db):db.execute('CREATE TABLE IF NOT EXISTS creator_rules(id TEXT PRIMARY KEY,doc TEXT NOT NULL)')
def read(db):
 setup(db)
 return dict(enabled=False,models=[dict(id=m,state='Catalog authenticated; prior PNG test; generation OFF',billing='Unknown',
   engine='Shared hosted image engine' if m.endswith('-image') else 'Dedicated image route; identity unproven') for m in MODELS],
   rules=[json.loads(r[0]) for r in db.execute('SELECT doc FROM creator_rules ORDER BY rowid')],
   video='Not ready: prior tests timed out; no playable video verified',capabilities=list(CAPABILITIES))

def save(db,data,seats):
 setup(db)
 allowed=set(FIELDS)|{'seat','capability','model','reviewer','tools','limit','id','revision'}
 if not isinstance(data,dict) or set(data)-allowed:raise ValueError('Unknown creator field or execution grant')
 record={}
 for field,limit in FIELDS.items():
  value=data.get(field)
  if not isinstance(value,str) or not 1<=len(value.strip())<=limit or SECRET.search(value) or any(ord(c)<32 and c not in '\n\t' for c in value):
   raise ValueError('Creator text is invalid or credential-like; do not enter secrets')
  record[field]=value.strip()
 for field in ('seat','reviewer'):
  value=data.get(field,'')
  if value and (value not in seats or not value.startswith(('design/worker-','content/worker-','qa/worker-'))):raise ValueError('Select an existing creator/QA worker or Unassigned')
  record[field]=value
 if record['seat'] and record['seat']==record['reviewer']:raise ValueError('Choose an independent reviewer')
 if data.get('capability') not in CAPABILITIES or data.get('model','') not in ('',*MODELS):raise ValueError('Choose a known capability and model reference')
 if data.get('tools')!=[] or type(data.get('limit')) is not int or not 1<=data['limit']<=5:raise ValueError('Tools are not granted; set a draft limit from 1 to 5')
 identity=data.get('id');revision=0
 if identity:
  if not isinstance(identity,str):raise ValueError('Invalid creator rule')
  row=db.execute('SELECT doc FROM creator_rules WHERE id=?',(identity,)).fetchone()
  if not row or type(data.get('revision')) is not int or json.loads(row[0])['revision']!=data['revision']:raise ValueError('Creator rule changed; refresh')
  revision=data['revision']+1
 else:
  if db.execute('SELECT COUNT(*) FROM creator_rules').fetchone()[0]>=40:raise ValueError('Creator rule limit reached')
  identity=uuid.uuid4().hex
 record.update(id=identity,revision=revision,capability=data['capability'],model=data.get('model',''),tools=[],limit=data['limit'],
               enabled=False,approval='Draft only; media generation prohibited',capability_verified=False)
 db.execute('INSERT OR REPLACE INTO creator_rules VALUES(?,?)',(identity,json.dumps(record)))
 return record

def generate(data):raise PermissionError('Media generation is disabled; a creator rule grants no execution authority')
