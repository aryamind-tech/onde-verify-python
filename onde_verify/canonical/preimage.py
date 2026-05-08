# Copyright (c) 2026 Aryamind SARL
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     https://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""Canonical preimage encoding — Python reference implementation.

Spec: ``onde/docs/onde_technical_spec_v3.0.md`` §3.3 (normative).

Algorithm (verbatim from the spec)::

    preimage = parent_hash                               (32 raw bytes)
            ‖ hlc                                        (8 bytes,  big-endian signed int64)
            ‖ schema_hash                                (32 raw bytes)
            ‖ producer_key_fingerprint                   (32 raw bytes)
            ‖ intended_after_total_bytes                 (4 bytes,  big-endian signed int32, value = N × 32)
            ‖ intended_after[0..N-1]                     (N × 32 raw bytes, concatenated)
            ‖ payload_length                             (4 bytes,  big-endian signed int32)
            ‖ payload                                    (payload_length raw bytes)

    event_hash = SHA-256(preimage)

The first four fields are fixed-size and concatenate without length prefixes.
Only ``intended_after`` and ``payload`` carry length prefixes.
"""

from __future__ import annotations

import hashlib
import struct
from typing import Sequence

# Fixed sizes in bytes (mirror Java constants in HashComputer / EventHash).
_HASH_LEN = 32
_FINGERPRINT_LEN = 32
_LONG_BYTES = 8
_INT_BYTES = 4


def preimage(
    parent_hash: bytes,
    hlc: int,
    schema_hash: bytes,
    producer_key_fingerprint: bytes,
    payload: bytes,
    intended_after: Sequence[bytes],
) -> bytes:
    """Compute the canonical preimage for an Onde event.

    Parameters mirror ``io.onde.protocol.chain.HashComputer.preimage`` in the
    Java reference.

    Raises:
        ValueError: if any fixed-length field has the wrong size, or if the
            ``intended_after`` total byte length would overflow a Java
            ``int32`` (matches the Java reference's bounds check).
    """
    if len(parent_hash) != _HASH_LEN:
        raise ValueError(
            f"parent_hash must be {_HASH_LEN} bytes, got {len(parent_hash)}"
        )
    if len(schema_hash) != _HASH_LEN:
        raise ValueError(
            f"schema_hash must be {_HASH_LEN} bytes, got {len(schema_hash)}"
        )
    if len(producer_key_fingerprint) != _FINGERPRINT_LEN:
        raise ValueError(
            f"producer_key_fingerprint must be {_FINGERPRINT_LEN} bytes, "
            f"got {len(producer_key_fingerprint)}"
        )
    for i, h in enumerate(intended_after):
        if len(h) != _HASH_LEN:
            raise ValueError(
                f"intended_after[{i}] must be {_HASH_LEN} bytes, got {len(h)}"
            )

    intended_total = len(intended_after) * _HASH_LEN
    if intended_total > 0x7FFFFFFF:  # Integer.MAX_VALUE
        raise ValueError(f"intended_after list too large: {len(intended_after)}")

    parts = [
        parent_hash,
        struct.pack(">q", hlc),
        schema_hash,
        producer_key_fingerprint,
        struct.pack(">i", intended_total),
        *intended_after,
        struct.pack(">i", len(payload)),
        payload,
    ]
    return b"".join(parts)


def event_hash(
    parent_hash: bytes,
    hlc: int,
    schema_hash: bytes,
    producer_key_fingerprint: bytes,
    payload: bytes,
    intended_after: Sequence[bytes],
) -> bytes:
    """Compute the SHA-256 of the canonical preimage. The event's identity hash."""
    return hashlib.sha256(
        preimage(
            parent_hash,
            hlc,
            schema_hash,
            producer_key_fingerprint,
            payload,
            intended_after,
        )
    ).digest()
