"""Probability and uncertainty contracts are checked with hand-calculated matrices."""
import math

import numpy as np
import pandas as pd
import pytest


@pytest.mark.parametrize('values,expected', [([[0, 1], [2, 3]], False), ([[0, -1], [2, 3]], True), ([[0, np.nan]], False)])
def test_negative_density_detection(helpers, values, expected):
    assert helpers['misc'].has_negative_values(pd.DataFrame(values)) is expected


def test_clean_distinguishes_zero_density_from_unavailable_regions(helpers):
    original = pd.DataFrame([[np.nan, -1, 3], [0, 2, -1]], columns=['a', 'b', 'c'])
    expected = pd.DataFrame([[0.0, np.nan, 3.0], [0.0, 2.0, np.nan]], columns=['a', 'b', 'c'])
    pd.testing.assert_frame_equal(helpers['normalization_functions'].clean(original), expected)


@pytest.mark.parametrize('pseudocount,expected', [(1, [[0.25, 0.75], [0.5, 0.5]]), (2, [[1/3, 2/3], [0.5, 0.5]])])
def test_pdf_rows_sum_to_one_with_declared_pseudocount(helpers, pseudocount, expected):
    density = pd.DataFrame([[0.0, 2.0], [2.0, 2.0]], index=['first', 'second'], columns=['left', 'right'])
    result = helpers['normalization_functions'].calculate_pdf(density, pseudocount=pseudocount)
    np.testing.assert_allclose(result.values, expected)
    np.testing.assert_allclose(result.sum(axis=1), [1, 1])
    assert result.index.tolist() == density.index.tolist()
    assert result.columns.tolist() == density.columns.tolist()


def test_pdf_default_pseudocount_and_minimum_density_filter(helpers):
    module = helpers['normalization_functions']
    result = module.calculate_pdf(pd.DataFrame([[1.0, 3.0]], index=['event']))
    np.testing.assert_allclose(result.values, [[1/3, 2/3]])
    filtered = module.calculate_pdf(pd.DataFrame([[0.0, 0.0], [2.0, 0.0]], index=['empty', 'kept']), pseudocount=1, min_density_threshold=1)
    assert filtered.index.tolist() == ['kept']
    np.testing.assert_allclose(filtered.values, [[0.75, 0.25]])


def test_per_region_subtraction_aligns_ip_and_input_probabilities(helpers):
    ip = pd.DataFrame([[1.0, 3.0], [4.0, 0.0]], index=['a', 'b'], columns=['left', 'right'])
    background = pd.DataFrame([[2.0, 2.0], [2.0, 2.0]], index=['b', 'a'], columns=['left', 'right'])
    result = helpers['normalization_functions'].normalize_and_per_region_subtract(ip, background, 1, 1)
    np.testing.assert_allclose(result.loc[['a', 'b']].values, [[-1/6, 1/6], [1/3, -1/3]])
    np.testing.assert_allclose(result.sum(axis=1), 0, atol=1e-12)


@pytest.mark.parametrize('p,q,n,expected', [(0.5, 0.5, 100, 0.05), (0.0, 1.0, 10, 0.0), (0.25, 0.75, 25, math.sqrt(0.1875)/5)])
def test_binomial_standard_error(helpers, p, q, n, expected):
    assert helpers['normalization_functions'].dev(p, q, n) == pytest.approx(expected)


def test_legacy_event_counts_repeat_number_of_regions(helpers):
    frame = pd.DataFrame([[1.0, np.nan, 3], [2, 4, 5]])
    assert helpers['normalization_functions'].calculate_num_events(frame, legacy=True) == [2, 2, 2]


def test_trimmed_means_keep_masked_values_and_sample_uncertainty(helpers):
    frame = pd.DataFrame({'a': [0.0, 1.0, 2.0, 100.0], 'b': [10.0, 20.0, 30.0, 40.0]})
    means, sems, stds, merged = helpers['normalization_functions'].get_means_and_sems_with_merged(frame, conf=0.5)
    np.testing.assert_allclose(means, [1.5, 25.0])
    np.testing.assert_allclose(sems, [0.5, 5.0])
    np.testing.assert_allclose(stds, [math.sqrt(0.5), math.sqrt(50)])
    assert merged.index.tolist() == frame.index.tolist()
    assert merged.loc[[0, 3]].isna().all().all()
    np.testing.assert_allclose(merged.loc[[1, 2]].values, [[1, 20], [2, 30]])
