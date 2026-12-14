"""Local table and filename helpers preserve documented labels and values."""
import pandas as pd
import pytest


@pytest.mark.parametrize('keep,expected', [(True, 'sample.density.csv'), (False, 'sample.density')])
def test_sane_filename_discards_directories(helpers, keep, expected):
    assert helpers['misc'].sane('/synthetic/dir/sample.density.csv', keep_ext=keep) == expected


@pytest.mark.parametrize('separator', [',', '\t'])
def test_read_table_respects_delimiter_and_index(helpers, tmp_path, separator):
    path = tmp_path / 'density.txt'
    frame = pd.DataFrame({'left': [1, 3], 'right': [2, 4]}, index=['first', 'second'])
    frame.to_csv(path, sep=separator)
    result = helpers['misc'].read_file(str(path), sep=separator, index_col=0)
    pd.testing.assert_frame_equal(result, frame)
