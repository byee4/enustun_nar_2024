"""Density APIs use real tiny bigWigs and an indexed two-read BAM."""
import pyBigWig
import pysam
import pytest


@pytest.fixture
def density(helpers, tmp_path):
    positive, negative = tmp_path / 'positive.bw', tmp_path / 'negative.bw'
    for path, values in [(positive, [1.0, 2.0, 3.0, 4.0]), (negative, [-10.0, -20.0, -30.0, -40.0])]:
        with pyBigWig.open(str(path), 'w') as handle:
            handle.addHeader([('chr1', 100)])
            handle.addEntries(['chr1'] * 4, [0, 1, 2, 3], ends=[1, 2, 3, 4], values=values)
    bam = tmp_path / 'reads.bam'
    with pysam.AlignmentFile(str(bam), 'wb', header={'HD': {'VN': '1.6', 'SO': 'coordinate'}, 'SQ': [{'SN': 'chr1', 'LN': 100}]}) as handle:
        for index in range(2):
            read = pysam.AlignedSegment()
            read.query_name = f'synthetic{index}'
            read.query_sequence = 'AAAA'
            read.flag = 0
            read.reference_id = 0
            read.reference_start = index * 10
            read.mapping_quality = 60
            read.cigarstring = '4M'
            read.query_qualities = pysam.qualitystring_to_array('IIII')
            handle.write(read)
    pysam.index(str(bam))
    result = helpers['density'].ReadDensity(str(positive), str(negative), name='synthetic', bam=str(bam))
    yield result
    result.pos.close()
    result.neg.close()
    result.bam.close()


def test_mapped_count_and_one_read_rpm_pseudocount(density):
    assert density.total_mapped() == 2
    assert density.pseudocount() == 500000.0


def test_density_coordinates_follow_strand(density):
    assert density.values('chr1', 1, 3, '+') == [2.0, 3.0]
    assert density.values('chr1', 1, 3, '-') == [-30.0, -20.0]


@pytest.mark.xfail(strict=True, reason='Known RPM conversion defect: https://github.com/byee4/enustun_nar_2024/issues/1')
def test_one_read_rpm_converts_back_to_one_raw_read(density):
    assert density.rpm_to_r(density.pseudocount()) == pytest.approx(1.0)
