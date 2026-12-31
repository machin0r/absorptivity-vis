import pytest

from gusarov import (
    optical_depth,
    powder_absorptivity,
    powder_absorptivity_semi_infinite,
)


def test_optical_depth():
    assert optical_depth(0.6, 60.0, 30.0) == pytest.approx(1.8)


@pytest.mark.parametrize("surface", [0.05, 0.3, 0.7])
def test_thick_bed_approaches_semi_infinite_limit(surface):
    thick = powder_absorptivity(surface, 0.6, 5000.0, 30.0)
    assert thick == pytest.approx(powder_absorptivity_semi_infinite(surface))


@pytest.mark.parametrize("surface", [0.05, 0.3, 0.7])
def test_powder_absorbs_more_than_a_flat_surface(surface):
    assert surface < powder_absorptivity(surface, 0.6, 40.0, 30.0) <= 1.0
