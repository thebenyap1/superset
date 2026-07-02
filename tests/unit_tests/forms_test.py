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
from typing import Any

from superset.forms import (
    CommaSeparatedListField,
    filter_not_empty_values,
    JsonListField,
)


def _make_field(field_class: type) -> Any:
    """Instantiate a WTForms Field without a full form by calling __new__."""
    field: Any = object.__new__(field_class)
    field.data = []
    return field


def test_json_list_field_value_serializes_to_json() -> None:
    field = _make_field(JsonListField)
    field.data = ["a", "b", "c"]
    assert field._value() == '["a", "b", "c"]'


def test_json_list_field_value_empty_list() -> None:
    field = _make_field(JsonListField)
    field.data = []
    assert field._value() == "[]"


def test_json_list_field_process_formdata_parses_json() -> None:
    field = _make_field(JsonListField)
    field.process_formdata(['["x", "y"]'])
    assert field.data == ["x", "y"]


def test_json_list_field_process_formdata_empty_string() -> None:
    field = _make_field(JsonListField)
    field.process_formdata([""])
    assert field.data == []


def test_json_list_field_process_formdata_empty_list() -> None:
    field = _make_field(JsonListField)
    field.process_formdata([])
    assert field.data == []


def test_comma_separated_list_field_value_joins() -> None:
    field = _make_field(CommaSeparatedListField)
    field.data = ["one", "two", "three"]
    assert field._value() == "one, two, three"


def test_comma_separated_list_field_value_empty() -> None:
    field = _make_field(CommaSeparatedListField)
    field.data = []
    assert field._value() == ""


def test_comma_separated_list_field_process_formdata_splits() -> None:
    field = _make_field(CommaSeparatedListField)
    field.process_formdata(["a, b ,c"])
    assert field.data == ["a", "b", "c"]


def test_comma_separated_list_field_process_formdata_single() -> None:
    field = _make_field(CommaSeparatedListField)
    field.process_formdata(["only"])
    assert field.data == ["only"]


def test_comma_separated_list_field_process_formdata_empty() -> None:
    field = _make_field(CommaSeparatedListField)
    field.process_formdata([])
    assert field.data == []


def test_filter_not_empty_values_returns_none_for_none() -> None:
    assert filter_not_empty_values(None) is None


def test_filter_not_empty_values_returns_none_for_empty_list() -> None:
    assert filter_not_empty_values([]) is None


def test_filter_not_empty_values_returns_none_for_all_falsy() -> None:
    assert filter_not_empty_values(["", 0, None, False]) is None


def test_filter_not_empty_values_filters_falsy() -> None:
    result = filter_not_empty_values(["a", "", "b", None])
    assert result == ["a", "b"]


def test_filter_not_empty_values_keeps_all_truthy() -> None:
    result = filter_not_empty_values(["x", "y"])
    assert result == ["x", "y"]
