"""Documented event normalization with explicit modern and legacy runtimes."""

import importlib.util
from pathlib import Path

import numpy as np
import pandas as pd
import pytest
from pandas.testing import assert_frame_equal


@pytest.fixture
def api(monkeypatch):
    path = (
        Path(__file__).resolve().parents[1] / "07_metagene/normalization_functions.py"
    )
    monkeypatch.syspath_prepend(str(path.parent))
    spec = importlib.util.spec_from_file_location("event_normalization_api", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.mark.parametrize(
    "values,events,expected",
    [
        ([10, 20, 30, 40, 50], [10, 10, 10, 10, 5], [1, 2, 3, 4, 10]),
        ([0, 0.5, 9], [3, 2, 3], [0, 0.25, 3]),
    ],
)
def test_division_uses_each_positions_event_count(api, values, events, expected):
    original_values, original_events = values.copy(), events.copy()
    assert api.divide_by_num_events(values, events) == expected
    assert values == original_values
    assert events == original_events


@pytest.mark.parametrize(
    "values,pseudocount,expected",
    [
        ([2, -3, 0], 0.5, 6.5),
        ([-2, -4], 1, 8),
        ([2, -3, np.nan], 1, 7),
        ([0, 0], 0, 1),
        ([np.nan, np.nan], 0.5, 1),
    ],
)
def test_absolute_sum_adds_pseudocount_per_present_value(
    api, values, pseudocount, expected
):
    assert api.get_abs_sum(pd.Series(values), pseudocount) == expected


legacy_only = pytest.mark.skipif(
    int(pd.__version__.split(".")[0]) >= 2,
    reason="The original DataFrame.iteritems API is exercised by the separate pandas 1.x CI job",
)


@legacy_only
@pytest.mark.parametrize(
    "values,confidence,mean,sem,std",
    [
        ([1, 2, 3], 1.0, 2.0, 1 / np.sqrt(3), 1.0),
        ([0, 1, 2, 3, 100], 0.6, 2.0, 1 / np.sqrt(3), 1.0),
        ([1, np.nan, 3], 1.0, 2.0, 1.0, np.sqrt(2)),
    ],
)
def test_position_summary_trims_tails_and_ignores_missing_values(
    api, values, confidence, mean, sem, std
):
    frame = pd.DataFrame({"position": values})
    original = frame.copy(deep=True)
    means, sems, deviations, merged = api.get_means_and_sems(frame, confidence)
    assert means == pytest.approx([mean])
    assert sems == pytest.approx([sem])
    assert deviations == pytest.approx([std])
    assert merged is None
    assert_frame_equal(frame, original)
