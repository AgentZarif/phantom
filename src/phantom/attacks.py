"""Post-disclosure classical attacks for binary-phase ciphertext copies.

These are small-instance/reference routines. The Hadamard-sampling attack is
implemented as a model of a splitter that measures each copy in a fixed
Hadamard basis before learning f, then lets each recipient decode the shared
classical outcomes after f is disclosed.
"""

from __future__ import annotations

from collections.abc import Callable, Sequence

import numpy as np

from .states import _phase_signs, _validate_n_x

BitFunction = Callable[[int], int]


def _fwht(values: np.ndarray) -> np.ndarray:
    """Return the unnormalised Walsh-Hadamard transform of a 1-D vector."""
    out = np.asarray(values, dtype=np.float64).copy()
    if out.ndim != 1 or out.size == 0 or (out.size & (out.size - 1)):
        raise ValueError("values must be a non-empty 1-D power-of-two vector")
    width = 1
    size = out.size
    while width < size:
        for base in range(0, size, 2 * width):
            left = out[base : base + width].copy()
            right = out[base + width : base + 2 * width].copy()
            out[base : base + width] = left + right
            out[base + width : base + 2 * width] = left - right
        width *= 2
    return out


def fourier_power_spectrum(n: int, f: BitFunction) -> np.ndarray:
    """Return q_f(u)=|2^-n sum_y (-1)^f(y)(-1)^(u dot y)|^2."""
    d = _validate_n_x(n)
    signs = _phase_signs(n, f)
    coefficients = _fwht(signs) / d
    probabilities = coefficients**2
    total = float(probabilities.sum())
    if not np.isfinite(total) or total <= 0.0:
        raise ValueError("invalid Fourier power spectrum")
    return probabilities / total


def hadamard_measurement_probabilities(
    n: int, x: int, f: BitFunction
) -> np.ndarray:
    """Return P[outcome=z | message=x, function=f] for H-basis measurement."""
    d = _validate_n_x(n, x)
    spectrum = fourier_power_spectrum(n, f)
    return spectrum[np.arange(d, dtype=np.int64) ^ x]


def ml_decode_hadamard_outcomes(
    n: int, outcomes: Sequence[int], f: BitFunction
) -> int:
    """Maximum-likelihood estimate of x from shared Hadamard outcomes.

    Recipients use the revealed f to calculate q_f and choose
    argmax_w product_j q_f(outcomes[j] XOR w). Ties resolve to the
    smallest integer candidate via numpy.argmax.

    Computing the complete spectrum costs O(n * 2^n) classically and
    is generally exponential in n; this routine is not a claimed QPT attack.
    """
    d = _validate_n_x(n)
    if len(outcomes) == 0:
        raise ValueError("at least one measurement outcome is required")
    observed = np.asarray(outcomes)
    if observed.ndim != 1:
        raise ValueError("outcomes must be a one-dimensional sequence")
    if not np.issubdtype(observed.dtype, np.integer):
        raise ValueError("outcomes must be integers")
    if np.any(observed < 0) or np.any(observed >= d):
        raise ValueError("each outcome must be in [0, 2^n)")

    q = fourier_power_spectrum(n, f)
    log_q = np.full(d, -np.inf, dtype=np.float64)
    positive = q > 0.0
    log_q[positive] = np.log(q[positive])

    candidates = np.arange(d, dtype=np.int64)
    scores = np.zeros(d, dtype=np.float64)
    for z in observed:
        scores += log_q[candidates ^ int(z)]
    return int(np.argmax(scores))


def sample_hadamard_outcomes(
    n: int,
    x: int,
    f: BitFunction,
    count: int,
    rng: np.random.Generator,
) -> np.ndarray:
    """Sample the fixed-basis splitter's outcomes for a simulation.

    A real splitter need not know f: it measures each received copy in the
    Hadamard basis. The f-dependent distribution is used here only to
    simulate the resulting Born probabilities.
    """
    d = _validate_n_x(n, x)
    if isinstance(count, bool) or not isinstance(count, int) or count <= 0:
        raise ValueError("count must be a positive integer")
    if not isinstance(rng, np.random.Generator):
        raise ValueError("rng must be a numpy.random.Generator")
    q = fourier_power_spectrum(n, f)
    noise = rng.choice(d, size=count, p=q)
    return np.bitwise_xor(noise, x)


def shift_bhattacharyya_overlaps(q: np.ndarray) -> np.ndarray:
    """Return beta(delta)=sum_u sqrt(q[u]q[u XOR delta]) for every delta.

    Uses two Walsh-Hadamard transforms, O(n 2^n) time and O(2^n) memory.
    beta(0)=1. For a nonzero shift, beta<1 means the two shifted
    measurement distributions are distinguishable.
    """
    probabilities = np.asarray(q, dtype=np.float64)
    if (
        probabilities.ndim != 1
        or probabilities.size == 0
        or (probabilities.size & (probabilities.size - 1))
        or np.any(probabilities < 0.0)
        or not np.isfinite(probabilities).all()
    ):
        raise ValueError("q must be a finite, nonnegative power-of-two vector")
    total = float(probabilities.sum())
    if not np.isclose(total, 1.0, atol=1e-9):
        raise ValueError("q must sum to one")

    root = np.sqrt(probabilities)
    d = probabilities.size
    transformed = _fwht(root) / np.sqrt(d)
    overlaps = _fwht(transformed**2)
    return np.clip(overlaps, 0.0, 1.0)


def max_nontrivial_shift_overlap(q: np.ndarray) -> float:
    """Return max beta(delta) over all nonzero XOR shifts."""
    overlaps = shift_bhattacharyya_overlaps(q)
    if overlaps.size == 1:
        return 0.0
    return float(np.max(overlaps[1:]))
