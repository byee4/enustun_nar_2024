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


@pytest.mark.parametrize("replacement", [None, -1, 5.5])
def test_mask_fills_only_missing_values(api, replacement):
    frame = pd.DataFrame({"z": [2.0, np.nan, -3.0], "a": [np.nan, 0.0, 4.0]})
    original = frame.copy(deep=True)
    fill = 0 if replacement is None else replacement
    actual = api.mask(frame) if replacement is None else api.mask(frame, replacement)
    expected = pd.DataFrame({"z": [2.0, fill, -3.0], "a": [fill, 0.0, 4.0]})
    assert_frame_equal(actual, expected)
    assert_frame_equal(frame, original)


legacy_only = pytest.mark.skipif(
    int(pd.__version__.split(".")[0]) >= 2,
    reason="The original DataFrame.iteritems API is exercised by the separate pandas 1.x CI job",
)


@legacy_only
@pytest.mark.parametrize(
    "percent,bottom,top",
    [(25, [1.0, 10.0], [9.0, 40.0]),
     (50, [2.0, 15.0], [8.0, 35.0]),
     (100, [5.0, 25.0], [5.0, 25.0])],
)
def test_tail_medians_use_percent_units_and_present_rows(api, percent, bottom, top):
    frame = pd.DataFrame({"z": [9.0, 1.0, 7.0, 3.0, np.nan],
                          "a": [40.0, 10.0, np.nan, 20.0, 30.0]})
    original = frame.copy(deep=True)
    actual_bottom, actual_top = api.median_bottom_top_values_from_dataframe(
        frame, bottom_percent=percent, top_percent=percent
    )
    assert actual_bottom == pytest.approx(bottom)
    assert actual_top == pytest.approx(top)
    assert_frame_equal(frame, original)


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
