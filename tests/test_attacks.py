import numpy as np
import pytest

from phantom.attacks import (
    fourier_power_spectrum,
    hadamard_measurement_probabilities,
    max_nontrivial_shift_overlap,
    ml_decode_hadamard_outcomes,
    sample_hadamard_outcomes,
    shift_bhattacharyya_overlaps,
)
from phantom.states import binary_phase_state, hadamard_tensor


def test_hadamard_measurement_distribution_matches_born_rule():
    n = 3
    x = 5

    def f(y: int) -> int:
        return (y * 5 + y.bit_count()) & 1

    state = binary_phase_state(n, x, f)
    amplitudes = hadamard_tensor(n) @ state
    direct = np.abs(amplitudes) ** 2
    formula = hadamard_measurement_probabilities(n, x, f)
    assert np.allclose(direct, formula, atol=1e-12)
    assert np.isclose(formula.sum(), 1.0, atol=1e-12)


def test_fourier_power_spectrum_and_parseval_for_constant_function():
    q = fourier_power_spectrum(3, lambda y: 0)
    expected = np.zeros(8)
    expected[0] = 1.0
    assert np.allclose(q, expected, atol=1e-12)


def test_bent_function_has_uniform_spectrum_and_unit_overlaps():
    # f(y0,y1)=y0*y1 is a bent Boolean function on two bits.
    def bent(y: int) -> int:
        return ((y >> 0) & 1) & ((y >> 1) & 1)

    q = fourier_power_spectrum(2, bent)
    assert np.allclose(q, np.full(4, 0.25), atol=1e-12)
    overlaps = shift_bhattacharyya_overlaps(q)
    assert np.allclose(overlaps, np.ones(4), atol=1e-12)
    assert np.isclose(max_nontrivial_shift_overlap(q), 1.0, atol=1e-12)


def test_shift_overlaps_match_direct_definition():
    q = np.array([0.05, 0.15, 0.3, 0.5], dtype=np.float64)
    computed = shift_bhattacharyya_overlaps(q)
    direct = np.array(
        [sum(np.sqrt(q[u] * q[u ^ delta]) for u in range(4)) for delta in range(4)]
    )
    assert np.allclose(computed, direct, atol=1e-12)
    assert np.all(computed <= 1.0 + 1e-12)
    assert np.isclose(computed[0], 1.0, atol=1e-12)


def test_mle_recovers_when_measurement_noise_is_zero():
    n = 3
    x = 6
    outcomes = [x, x, x]
    assert ml_decode_hadamard_outcomes(n, outcomes, lambda y: 0) == x


def test_sampling_and_validation():
    rng = np.random.default_rng(17)
    outcomes = sample_hadamard_outcomes(2, 2, lambda y: 0, 10, rng)
    assert np.all(outcomes == 2)
    with pytest.raises(ValueError):
        ml_decode_hadamard_outcomes(2, [], lambda y: 0)
    with pytest.raises(ValueError):
        shift_bhattacharyya_overlaps(np.array([0.2, 0.2]))


def test_shift_overlap_is_tv_between_restriction_spectra():
    n = 4
    rng = np.random.default_rng(123)
    truth_table = rng.integers(0, 2, size=1 << n, dtype=np.int8)

    def f(y: int) -> int:
        return int(truth_table[y])

    q_full = fourier_power_spectrum(n, f)
    beta = shift_bhattacharyya_overlaps(q_full)[1]
    q_zero = fourier_power_spectrum(
        n - 1, lambda y: int(truth_table[2 * y])
    )
    q_one = fourier_power_spectrum(
        n - 1, lambda y: int(truth_table[2 * y + 1])
    )
    total_variation = 0.5 * np.abs(q_zero - q_one).sum()
    assert np.isclose(beta, total_variation, atol=1e-12)


def test_tv_overlap_has_the_claimed_euclidean_lipschitz_bound():
    n = 5
    m = 1 << (n - 1)
    rng = np.random.default_rng(20261224)

    def beta_from_pair(first: np.ndarray, second: np.ndarray) -> float:
        q_first = fourier_power_spectrum(
            n - 1, lambda y: int(first[y] < 0)
        )
        q_second = fourier_power_spectrum(
            n - 1, lambda y: int(second[y] < 0)
        )
        return float(0.5 * np.abs(q_first - q_second).sum())

    for _ in range(100):
        first = rng.choice(np.array([-1, 1]), size=m)
        second = rng.choice(np.array([-1, 1]), size=m)
        first_prime = rng.choice(np.array([-1, 1]), size=m)
        second_prime = rng.choice(np.array([-1, 1]), size=m)
        lhs = abs(
            beta_from_pair(first, second)
            - beta_from_pair(first_prime, second_prime)
        )
        distance = np.sqrt(
            np.sum((first - first_prime) ** 2)
            + np.sum((second - second_prime) ** 2)
        )
        rhs = np.sqrt(2.0 / m) * distance
        assert lhs <= rhs + 1e-12
