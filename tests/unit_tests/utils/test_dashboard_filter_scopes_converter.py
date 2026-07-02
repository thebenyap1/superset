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

from superset.utils.dashboard_filter_scopes_converter import (
    convert_filter_scopes,
    copy_filter_scopes,
)


def _make_filter_box(
    slice_id: int,
    params: str,
) -> MagicMock:
    fb = MagicMock()
    fb.id = slice_id
    fb.params = params
    return fb


def test_convert_filter_scopes_empty_filter_boxes() -> None:
    result = convert_filter_scopes({}, [])
    assert result == {}


def test_convert_filter_scopes_with_date_filter() -> None:
    fb = _make_filter_box(1, '{"date_filter": true}')
    result = convert_filter_scopes({}, [fb])
    assert 1 in result
    assert "__time_range" in result[1]
    assert result[1]["__time_range"]["scope"] == ["ROOT_ID"]


def test_convert_filter_scopes_with_time_column() -> None:
    fb = _make_filter_box(1, '{"show_sqla_time_column": true}')
    result = convert_filter_scopes({}, [fb])
    assert "__time_col" in result[1]


def test_convert_filter_scopes_with_time_granularity() -> None:
    fb = _make_filter_box(1, '{"show_sqla_time_granularity": true}')
    result = convert_filter_scopes({}, [fb])
    assert "__time_grain" in result[1]


def test_convert_filter_scopes_with_filter_configs() -> None:
    params = '{"filter_configs": [{"column": "country"}, {"column": "city"}]}'
    fb = _make_filter_box(1, params)
    result = convert_filter_scopes({}, [fb])
    assert "country" in result[1]
    assert "city" in result[1]


def test_convert_filter_scopes_with_immune_slices() -> None:
    params = '{"date_filter": true}'
    fb = _make_filter_box(1, params)
    json_metadata = {"filter_immune_slices": [10, 20]}
    result = convert_filter_scopes(json_metadata, [fb])
    assert set(result[1]["__time_range"]["immune"]) == {10, 20}


def test_convert_filter_scopes_with_immune_slice_fields() -> None:
    params = '{"filter_configs": [{"column": "country"}]}'
    fb = _make_filter_box(1, params)
    json_metadata = {
        "filter_immune_slice_fields": {"5": ["country"]},
    }
    result = convert_filter_scopes(json_metadata, [fb])
    assert 5 in result[1]["country"]["immune"]


def test_convert_filter_scopes_combined_immunity() -> None:
    params = '{"filter_configs": [{"column": "region"}]}'
    fb = _make_filter_box(1, params)
    json_metadata = {
        "filter_immune_slices": [10],
        "filter_immune_slice_fields": {"20": ["region"]},
    }
    result = convert_filter_scopes(json_metadata, [fb])
    immune = result[1]["region"]["immune"]
    assert 10 in immune
    assert 20 in immune


def test_convert_filter_scopes_empty_params() -> None:
    fb = _make_filter_box(1, "{}")
    result = convert_filter_scopes({}, [fb])
    assert result == {}


def test_convert_filter_scopes_null_params() -> None:
    fb = _make_filter_box(1, "")
    result = convert_filter_scopes({}, [fb])
    assert result == {}


def test_copy_filter_scopes_maps_ids() -> None:
    old_to_new = {1: 100, 2: 200, 3: 300}
    old_scopes = {
        1: {
            "country": {"scope": ["ROOT_ID"], "immune": [2, 3]},
        },
    }
    result = copy_filter_scopes(old_to_new, old_scopes)
    assert "100" in result
    assert result["100"]["country"]["immune"] == [200, 300]


def test_copy_filter_scopes_skips_unmapped_filters() -> None:
    old_to_new = {2: 200}
    old_scopes = {
        1: {"country": {"scope": ["ROOT_ID"], "immune": []}},
    }
    result = copy_filter_scopes(old_to_new, old_scopes)
    assert result == {}


def test_copy_filter_scopes_skips_unmapped_immune_ids() -> None:
    old_to_new = {1: 100, 2: 200}
    old_scopes = {
        1: {"country": {"scope": ["ROOT_ID"], "immune": [2, 999]}},
    }
    result = copy_filter_scopes(old_to_new, old_scopes)
    assert result["100"]["country"]["immune"] == [200]


def test_copy_filter_scopes_empty_input() -> None:
    result = copy_filter_scopes({}, {})
    assert result == {}
