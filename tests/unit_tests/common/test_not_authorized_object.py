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

from superset.common.not_authorized_object import (
    NotAuthorizedException,
    NotAuthorizedObject,
)


def test_not_authorized_object_getattr_raises() -> None:
    obj = NotAuthorizedObject("access this resource")
    with pytest.raises(NotAuthorizedException, match="access this resource"):
        _ = obj.some_attribute


def test_not_authorized_object_getitem_raises() -> None:
    obj = NotAuthorizedObject("access this resource")
    with pytest.raises(NotAuthorizedException, match="access this resource"):
        _ = obj["some_key"]


def test_not_authorized_exception_default_message() -> None:
    exc = NotAuthorizedException()
    assert str(exc) == "The user is not authorized to "


def test_not_authorized_exception_custom_message() -> None:
    exc = NotAuthorizedException("view dashboards")
    assert "view dashboards" in str(exc)


def test_not_authorized_exception_with_wrapped_exception() -> None:
    original = ValueError("original error")
    exc = NotAuthorizedException("do something", exception=original)
    assert "do something" in str(exc)
