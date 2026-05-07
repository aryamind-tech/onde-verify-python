# onde-verify (Python cross-implementation)

Status: **skeleton**. This package exists today only to hold the dual
payload mode (PM.01, spec v2.4) primitives — the full verifier lands in
prompt 09.06.

## What's here

* `onde_verify.content` — `ContentRef`, `OCR1_MAGIC`, the canonical
  protobuf encoder/decoder, and the well-known `CONTENT_REF_SCHEMA_HASH`
  used to discriminate by-reference events from inline ones. Mirrors the
  Java side in `io.onde.protocol.content`.

## What's NOT here yet

* `.owp` parsing (CBOR header + protobuf body + signature).
* Chain verification (Merkle path reconstruction, ECDSA P-256 signature
  check). These land in 09.06.

## Cross-impl corpus

The Python and Java implementations are kept in lock-step by a shared
corpus of hand-built fixtures. The corpus generator is
`tools/generate_corpus.py`; it produces `.owp` files (via the Java
reference) and computes the expected verifier verdict for each. Both
implementations run against the same corpus and must agree on every
case.

For PM.01 specifically the corpus needs:

* 10+ valid by-reference `.owp` files (small content, large content,
  various URI schemes).
* 5+ tampered by-reference files (modified `content_hash`, modified URI,
  mismatched content).

These are added to `tests/fixtures/` as part of the 09.06 cross-impl
work; the directory exists today as a placeholder.

## Tests

```
pip install -e .
pip install pytest
pytest tests/
```

The tests check Python-side correctness only. Cross-impl byte-identity
gates live in the corpus harness.
