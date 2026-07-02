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

from superset.commands.exceptions import (
    CommandException,
    CreateFailedError,
    DeleteFailedError,
    UpdateFailedError,
)
from superset.extensions.exceptions import (
    BundleValidationError,
    ExtensionCreateFailedError,
    ExtensionDeleteFailedError,
    ExtensionGetFailedError,
    ExtensionUpdateFailedError,
    ExtensionUpsertFailedError,
)


def test_extension_create_failed_error_hierarchy() -> None:
    exc = ExtensionCreateFailedError()
    assert isinstance(exc, CreateFailedError)
    assert isinstance(exc, CommandException)


def test_extension_get_failed_error_hierarchy() -> None:
    exc = ExtensionGetFailedError()
    assert isinstance(exc, CommandException)


def test_extension_delete_failed_error_hierarchy() -> None:
    exc = ExtensionDeleteFailedError()
    assert isinstance(exc, DeleteFailedError)
    assert isinstance(exc, CommandException)


def test_extension_update_failed_error_hierarchy() -> None:
    exc = ExtensionUpdateFailedError()
    assert isinstance(exc, UpdateFailedError)
    assert isinstance(exc, CommandException)


def test_extension_upsert_failed_error_hierarchy() -> None:
    exc = ExtensionUpsertFailedError()
    assert isinstance(exc, UpdateFailedError)


def test_bundle_validation_error_is_exception() -> None:
    exc = BundleValidationError("bad bundle")
    assert isinstance(exc, Exception)
    assert str(exc) == "bad bundle"
