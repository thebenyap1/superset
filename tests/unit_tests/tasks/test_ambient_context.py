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
from unittest.mock import MagicMock

import pytest

from superset.tasks.ambient_context import get_context, use_context


def test_get_context_raises_outside_execution() -> None:
    with pytest.raises(RuntimeError, match="outside task execution context"):
        get_context()


def test_use_context_sets_and_resets_context() -> None:
    mock_ctx = MagicMock()
    with use_context(mock_ctx):
        ctx = get_context()
        assert ctx is mock_ctx
    with pytest.raises(RuntimeError):
        get_context()


def test_use_context_resets_on_exception() -> None:
    mock_ctx = MagicMock()
    with pytest.raises(ValueError, match="test error"):
        with use_context(mock_ctx):
            raise ValueError("test error")
    with pytest.raises(RuntimeError):
        get_context()


def test_use_context_nested() -> None:
    ctx1 = MagicMock()
    ctx2 = MagicMock()
    with use_context(ctx1):
        assert get_context() is ctx1
        with use_context(ctx2):
            assert get_context() is ctx2
        assert get_context() is ctx1
