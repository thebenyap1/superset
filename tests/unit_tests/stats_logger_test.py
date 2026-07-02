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

from superset.stats_logger import BaseStatsLogger, DummyStatsLogger


def test_base_stats_logger_key_with_prefix() -> None:
    logger = BaseStatsLogger(prefix="myapp.")
    assert logger.key("metric") == "myapp.metric"


def test_base_stats_logger_key_without_prefix() -> None:
    logger = BaseStatsLogger(prefix="")
    assert logger.key("metric") == "metric"


def test_base_stats_logger_default_prefix() -> None:
    logger = BaseStatsLogger()
    assert logger.prefix == "superset"
    assert logger.key(".test") == "superset.test"


def test_base_stats_logger_incr_not_implemented() -> None:
    logger = BaseStatsLogger()
    with pytest.raises(NotImplementedError):
        logger.incr("key")


def test_base_stats_logger_decr_not_implemented() -> None:
    logger = BaseStatsLogger()
    with pytest.raises(NotImplementedError):
        logger.decr("key")


def test_base_stats_logger_timing_not_implemented() -> None:
    logger = BaseStatsLogger()
    with pytest.raises(NotImplementedError):
        logger.timing("key", 1.0)


def test_base_stats_logger_gauge_not_implemented() -> None:
    logger = BaseStatsLogger()
    with pytest.raises(NotImplementedError):
        logger.gauge("key", 1.0)


def test_dummy_stats_logger_incr_does_not_raise() -> None:
    logger = DummyStatsLogger()
    logger.incr("test.counter")


def test_dummy_stats_logger_decr_does_not_raise() -> None:
    logger = DummyStatsLogger()
    logger.decr("test.counter")


def test_dummy_stats_logger_timing_does_not_raise() -> None:
    logger = DummyStatsLogger()
    logger.timing("test.timer", 42.5)


def test_dummy_stats_logger_gauge_does_not_raise() -> None:
    logger = DummyStatsLogger()
    logger.gauge("test.gauge", 99.9)


def test_dummy_stats_logger_inherits_prefix() -> None:
    logger = DummyStatsLogger(prefix="custom.")
    assert logger.key("metric") == "custom.metric"
