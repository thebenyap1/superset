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
import numpy as np
import pandas as pd
import pytest

from superset.utils.pandas_postprocessing.histogram import histogram


def test_histogram_basic() -> None:
    df = pd.DataFrame({"val": [1, 2, 3, 4, 5]})
    result = histogram(df, column="val", groupby=None, bins=5)
    assert not result.empty
    assert len(result.columns) == 5


def test_histogram_returns_empty_for_empty_dataframe() -> None:
    df = pd.DataFrame({"val": pd.Series([], dtype=float)})
    result = histogram(df, column="val", groupby=None, bins=5)
    assert result.empty


def test_histogram_drops_nan_values() -> None:
    df = pd.DataFrame({"val": [1.0, 2.0, np.nan, 4.0, 5.0]})
    result = histogram(df, column="val", groupby=None, bins=2)
    total_count = result.iloc[0].sum()
    assert total_count == 4


def test_histogram_raises_for_non_numeric() -> None:
    df = pd.DataFrame({"val": ["a", "b", "c"]})
    with pytest.raises(ValueError, match="non-numeric"):
        histogram(df, column="val", groupby=None, bins=3)


def test_histogram_cumulative() -> None:
    df = pd.DataFrame({"val": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]})
    result = histogram(df, column="val", groupby=None, bins=5, cumulative=True)
    values = result.iloc[0].values
    # cumulative means each bin is >= the previous
    for i in range(1, len(values)):
        assert values[i] >= values[i - 1]


def test_histogram_normalize() -> None:
    df = pd.DataFrame({"val": [1, 2, 3, 4, 5]})
    result = histogram(df, column="val", groupby=None, bins=5, normalize=True)
    total = result.iloc[0].sum()
    assert abs(total - 1.0) < 1e-10


def test_histogram_with_groupby() -> None:
    df = pd.DataFrame(
        {
            "group": ["A", "A", "A", "B", "B", "B"],
            "val": [1, 2, 3, 4, 5, 6],
        }
    )
    result = histogram(df, column="val", groupby=["group"], bins=3)
    assert "group" in result.columns
    assert len(result) == 2


def test_histogram_custom_bins() -> None:
    df = pd.DataFrame({"val": list(range(100))})
    result = histogram(df, column="val", groupby=None, bins=10)
    assert len(result.columns) == 10


def test_histogram_single_value() -> None:
    df = pd.DataFrame({"val": [5, 5, 5]})
    result = histogram(df, column="val", groupby=None, bins=3)
    assert not result.empty


def test_histogram_none_groupby_treated_as_empty() -> None:
    df = pd.DataFrame({"val": [1, 2, 3]})
    result_none = histogram(df, column="val", groupby=None, bins=3)
    result_empty = histogram(df, column="val", groupby=[], bins=3)
    assert result_none.shape == result_empty.shape
