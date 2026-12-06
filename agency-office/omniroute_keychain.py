"""Private macOS credential broker. Never pass or print secrets as arguments."""
import ctypes as C
import json
import re
import sys

SERVICE=b'com.amo.office.preview.omniroute'
SEC=C.CDLL('/System/Library/Frameworks/Security.framework/Security')
CF=C.CDLL('/System/Library/Frameworks/CoreFoundation.framework/CoreFoundation')
SEC.SecKeychainAddGenericPassword.argtypes=[C.c_void_p,C.c_uint32,C.c_char_p,C.c_uint32,C.c_char_p,C.c_uint32,C.c_void_p,C.POINTER(C.c_void_p)]
SEC.SecKeychainAddGenericPassword.restype=C.c_int32
SEC.SecKeychainFindGenericPassword.argtypes=[C.c_void_p,C.c_uint32,C.c_char_p,C.c_uint32,C.c_char_p,C.POINTER(C.c_uint32),C.POINTER(C.c_void_p),C.POINTER(C.c_void_p)]
SEC.SecKeychainFindGenericPassword.restype=C.c_int32
SEC.SecKeychainItemFreeContent.argtypes=[C.c_void_p,C.c_void_p]
SEC.SecKeychainItemDelete.argtypes=[C.c_void_p]
CF.CFRelease.argtypes=[C.c_void_p]

def account_bytes(account):
    if not isinstance(account,str) or not re.fullmatch(r'(?:owner/omniroute-preview|office/portfolio-(?:delivery|growth|operations)|test-[a-f0-9]{20})',account):
        raise ValueError('Unknown credential recipient')
    return account.encode()

def get(account):
    a=account_bytes(account);length=C.c_uint32();data=C.c_void_p()
    code=SEC.SecKeychainFindGenericPassword(None,len(SERVICE),SERVICE,len(a),a,C.byref(length),C.byref(data),None)
    if code:raise ValueError('Keychain credential unavailable')
    try:return C.string_at(data,length.value).decode()
    finally:SEC.SecKeychainItemFreeContent(None,data)

def put(account,secret):
    a=account_bytes(account)
    if not isinstance(secret,str) or not 24<=len(secret)<=512 or any(c.isspace() for c in secret):
        raise ValueError('Invalid credential')
    try:old=get(account)
    except ValueError:old=None
    if old is not None:
        if old!=secret:raise ValueError('Existing credential differs; refusing overwrite')
        return
    raw=secret.encode()
    code=SEC.SecKeychainAddGenericPassword(None,len(SERVICE),SERVICE,len(a),a,len(raw),raw,None)
    if code:raise ValueError('Keychain storage failed')
    if get(account)!=secret:raise ValueError('Keychain read-back failed')

def delete_test(account):
    if not account.startswith('test-'):raise ValueError('Only disposable test items may be removed')
    a=account_bytes(account);item=C.c_void_p()
    code=SEC.SecKeychainFindGenericPassword(None,len(SERVICE),SERVICE,len(a),a,None,None,C.byref(item))
    if code:raise ValueError('Test item unavailable')
    try:
        if SEC.SecKeychainItemDelete(item):raise ValueError('Test cleanup failed')
    finally:CF.CFRelease(item)

def main():
    try:
        operation,account=sys.argv[1:]
        if operation=='delete-test':delete_test(account);result={'deleted_test_item':True}
        elif operation in ('put','verify'):
            raw=sys.stdin.buffer.read(2049)
            if len(raw)>2048:raise ValueError('Oversized credential envelope')
            secret=json.loads(raw)['secret']
            if operation=='put':put(account,secret);result={'stored':True}
            else:result={'verified':get(account)==secret}
            if result.get('verified') is False:raise ValueError('Credential mismatch')
        else:raise ValueError('Unknown operation')
        print(json.dumps(result))
    except Exception:
        print(json.dumps({'error':'Private credential operation failed'}),file=sys.stderr)
        raise SystemExit(1)

if __name__=='__main__':main()
