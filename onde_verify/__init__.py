"""Onde verifier — Python cross-implementation.

This package mirrors the Java reference verifier in ``onde-verify`` so that
``.owp`` files produced by Onde Store / Onde Witness can be verified by a
second, independent implementation. Cross-validation is the gate that
catches Java-specific encoding mistakes before they ship to customers.

Status: skeleton. The full verifier lands in prompt 09.06; this package
exists today to hold the dual-mode (PM.01, spec v2.4) primitives so the
contract is preserved while the rest of the verifier is built.
"""

__version__ = "0.1.0"
