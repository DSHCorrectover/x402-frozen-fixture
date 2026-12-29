#!/usr/bin/env python3
"""Offline-ish verification of the frozen fixture. Stdlib only.
Usage: python3 verify_fixture.py [RPC_URL]   (default: https://sepolia.base.org)
Checks: (1) digest recomputes from canonical bytes; (2) inclusion claims hold on-chain;
(3) timestamp/inclusion kept separate from measurement correctness."""
import json,sys,urllib.request,hashlib
f=json.load(open('fixture.json'))
RPC=sys.argv[1] if len(sys.argv)>1 else "https://sepolia.base.org"
def rpc(m,p):
    r=urllib.request.Request(RPC,data=json.dumps({"jsonrpc":"2.0","id":1,"method":m,"params":p}).encode(),headers={"Content-Type":"application/json","User-Agent":"curl/8.5.0"})
    return json.load(urllib.request.urlopen(r,timeout=30))['result']
ok=[]
m=f['measurement']; inc=f['inclusion']; rec=m['record']
# 1 digest
canon=bytes.fromhex(m['canonical_bytes_hex'])
assert json.dumps(rec,sort_keys=True,separators=(',',':')).encode()==canon, "canonical mismatch"
ok.append(("sha256(canonical bytes) == digest", hashlib.sha256(canon).hexdigest()==m['sha256']))
# 2 binding: outer identifier must be the measured transaction (meloliva14, x402#4127)
ok.append(("transaction identifier matches record.transaction_hash", f['transaction_identifier'].lower()==rec['transaction_hash'].lower()))
ok.append(("record.block_hash matches inclusion.block_hash", rec['block_hash'].lower()==inc['block_hash'].lower()))
# 2 inclusion on-chain
rc=rpc("eth_getTransactionReceipt",[f['transaction_identifier']])
ok.append(("receipt exists", rc is not None))
ok.append(("receipt txHash == record.transaction_hash", rc and rc['transactionHash'].lower()==rec['transaction_hash'].lower()))
ok.append(("tx in claimed block", rc and rc['blockHash']==inc['block_hash']))
b=rpc("eth_getBlockByNumber",[hex(rec['block_number']),False])
ok.append(("block hash matches", b['hash']==inc['block_hash']))
ok.append(("transactionsRoot matches", b['transactionsRoot']==inc['transactions_root']))
# 3 separation
ok.append(("inclusion section separate from measurement", 'measurement' in f and 'inclusion' in f and f['measurement']['record']['block_timestamp_unix']==int(b['timestamp'],16)))
for name,v in ok: print(("PASS" if v else "FAIL"), name)
sys.exit(0 if all(v for _,v in ok) else 1)
