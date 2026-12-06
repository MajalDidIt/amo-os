"""Atomic, principal-bound receipts for an explicitly replayable local request."""
import hashlib
import json
import uuid


class Replay:
    def __init__(self,conn,principal,data,allowed):
        self.conn=conn
        self.principal=principal
        self.key=None
        self.digest=None
        self.cached=None
        if 'request_id' not in data:
            return
        if data.get('action') not in allowed:
            raise ValueError('Request replay is not available for this operation.')
        key=data['request_id']
        if not isinstance(key,str):
            raise ValueError('Use a new UUIDv4 request ID.')
        try:
            valid=uuid.UUID(key)
        except ValueError:
            raise ValueError('Use a new UUIDv4 request ID.') from None
        if valid.version!=4 or str(valid)!=key:
            raise ValueError('Use a new UUIDv4 request ID.')
        packet={name:value for name,value in data.items() if name!='request_id'}
        try:
            canonical=json.dumps(packet,sort_keys=True,separators=(',',':'),ensure_ascii=True,allow_nan=False)
        except (TypeError,ValueError):
            raise ValueError('The request must be valid JSON.') from None
        self.key=key
        self.digest=hashlib.sha256(canonical.encode()).hexdigest()
        conn.execute('''CREATE TABLE IF NOT EXISTS request_receipts(
            principal TEXT NOT NULL,request_id TEXT NOT NULL,payload_digest TEXT NOT NULL,
            response_json TEXT NOT NULL,PRIMARY KEY(principal,request_id))''')
        row=conn.execute('SELECT payload_digest,response_json FROM request_receipts '
                         'WHERE principal=? AND request_id=?',(principal,key)).fetchone()
        if row:
            if row[0]!=self.digest:
                raise ValueError('Request ID was already used for a different request.')
            self.cached=json.loads(row[1])

    def save(self,response):
        if self.key is not None:
            response=dict(response,request_id=self.key)
            self.conn.execute('INSERT INTO request_receipts VALUES(?,?,?,?)',
                              (self.principal,self.key,self.digest,json.dumps(response,ensure_ascii=True)))
        return response
