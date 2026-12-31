import pytest

from fresnel import fresnel_absorptivity, fresnel_components, fresnel_vs_angle

# Representative of iron near 1064 nm
N, K = 3.0, 4.0


def test_normal_incidence_matches_closed_form():
    expected = 4 * N / ((N + 1) ** 2 + K**2)
    A_s, A_p = fresnel_components(N, K, 0.0)
    assert A_s == pytest.approx(expected)
    assert A_p == pytest.approx(expected)


def test_dielectric_absorbs_all_p_light_at_brewster_angle():
    # tan(theta_B) = n, so n = sqrt(3) gives 60 degrees
    _, A_p = fresnel_components(3**0.5, 0.0, 60.0)
    assert A_p == pytest.approx(1.0)


def test_s_absorptivity_falls_with_angle_and_p_exceeds_s():
    _, A_s, A_p, _ = fresnel_vs_angle(N, K)
    assert all(later < earlier for earlier, later in zip(A_s, A_s[1:]))
    assert all(p > s for s, p in zip(A_s[1:], A_p[1:]))


@pytest.mark.parametrize("polarisation", ["circular", "unpolarised"])
def test_mixed_polarisation_is_the_mean(polarisation):
    A_s, A_p, A_surface = fresnel_absorptivity(N, K, 45.0, polarisation)
    assert A_surface == pytest.approx((A_s + A_p) / 2)


def test_single_polarisation_is_selected():
    A_s, A_p = fresnel_components(N, K, 45.0)
    assert fresnel_absorptivity(N, K, 45.0, "s")[2] == A_s
    assert fresnel_absorptivity(N, K, 45.0, "p")[2] == A_p
