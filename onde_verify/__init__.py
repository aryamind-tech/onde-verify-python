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
