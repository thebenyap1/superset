# Licensed to the Apache Software Foundation (ASF) under one
# or more contributor license agreements.  See the NOTICE file
# distributed with this work for additional information
# regarding copyright ownership.  The ASF licenses this file
# to you under the Apache License, Version 2.0 (the
# "License"); you may not use this file except in compliance
# with the License.  You may obtain a copy of the License at
#
#   http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing,
# software distributed under the License is distributed on an
# "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY
# KIND, either express or implied.  See the License for the
# specific language governing permissions and limitations
# under the License.
import pytest

from superset.utils.public_interfaces import (
    compute_class_hash,
    compute_func_hash,
    compute_hash,
    get_warning_message,
)


def _sample_function(x: int, y: str) -> bool:
    return True


class _SampleClass:
    def __init__(self, name: str) -> None:
        self.name = name

    def greet(self) -> str:
        return f"Hello, {self.name}"

    def _private(self) -> None:
        pass


def test_compute_func_hash_returns_string() -> None:
    result = compute_func_hash(_sample_function)
    assert isinstance(result, str)
    assert len(result) > 0


def test_compute_func_hash_is_deterministic() -> None:
    h1 = compute_func_hash(_sample_function)
    h2 = compute_func_hash(_sample_function)
    assert h1 == h2


def test_compute_func_hash_differs_for_different_signatures() -> None:
    def func_a(x: int) -> None:
        pass

    def func_b(x: str) -> None:
        pass

    assert compute_func_hash(func_a) != compute_func_hash(func_b)


def test_compute_class_hash_returns_string() -> None:
    result = compute_class_hash(_SampleClass)
    assert isinstance(result, str)
    assert len(result) > 0


def test_compute_class_hash_is_deterministic() -> None:
    h1 = compute_class_hash(_SampleClass)
    h2 = compute_class_hash(_SampleClass)
    assert h1 == h2


def test_compute_hash_dispatches_function() -> None:
    result = compute_hash(_sample_function)
    assert result == compute_func_hash(_sample_function)


def test_compute_hash_dispatches_class() -> None:
    result = compute_hash(_SampleClass)
    assert result == compute_class_hash(_SampleClass)


def test_compute_hash_raises_for_invalid_object() -> None:
    with pytest.raises(Exception, match="Invalid object"):
        compute_hash(42)  # type: ignore


def test_get_warning_message_contains_object_name() -> None:
    msg = get_warning_message(_sample_function, "abc123")
    assert "_sample_function" in msg
    assert "abc123" in msg
    assert "SIP-57" in msg


def test_get_warning_message_for_class() -> None:
    msg = get_warning_message(_SampleClass, "xyz789")
    assert "_SampleClass" in msg
    assert "xyz789" in msg
