# x402-frozen-fixture

A frozen test-network fixture offered to the x402 measurement-reference profile
discussion (x402-foundation/x402 #4127): one real Base Sepolia transaction,
frozen as exact canonical bytes + sha256 digest, with on-chain inclusion
evidence kept strictly separate from measurement correctness. No live payment
or transaction is involved.

## Contents
- `fixture.json` - the frozen fixture (measurement / inclusion / transaction_identifier)
- `verify_fixture.py` - stdlib-only verifier: `python3 verify_fixture.py [RPC_URL]`
  (default RPC `https://sepolia.base.org`; any Base Sepolia RPC works)

## What the verifier checks
1. Canonical bytes re-serialize to the record and hash to the published sha256.
2. On-chain inclusion: receipt blockHash == inclusion.block_hash; block hash and
   transactionsRoot match the claimed values from any independent RPC.
3. Timestamp/inclusion claims live in a separate section and never override
   measurement correctness fields.

## Provenance
- network: base-sepolia, block 76774409, tx 0x6b92ccb1e99e9ceebd8012...
- digest: e774951e49654c6a65f133b2ba3dec6a3015dd7db57431ea95bb8b4a07bde922
- submitted by Guigui Wang (Correctover), 2026-12-26
