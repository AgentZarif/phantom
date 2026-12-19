"""Tiny-instance reference primitives for binary-phase quantum states.

Dense arrays are exponentially sized in n and intended only for small n.
"""

from __future__ import annotations

from collections.abc import Callable

import numpy as np

BitFunction = Callable[[int], int]


def _validate_n_x(n: int, x: int | None = None) -> int:
    if isinstance(n, bool) or not isinstance(n, int) or n < 0:
        raise ValueError("n must be a non-negative integer")
    d = 1 << n
    if x is not None and (
        isinstance(x, bool) or not isinstance(x, int) or not 0 <= x < d
    ):
        raise ValueError("x must be an integer in [0, 2^n)")
    return d


def _phase_signs(n: int, f: BitFunction) -> np.ndarray:
    d = _validate_n_x(n)
    signs = np.empty(d, dtype=np.float64)
    for y in range(d):
        fy = f(y)
        if fy not in (0, 1):
            raise ValueError("f(y) must be a bit for every y")
        signs[y] = -1.0 if fy else 1.0
    return signs


def hadamard_tensor(n: int) -> np.ndarray:
    """Return H tensor n; dense storage makes this suitable only for small n."""
    _validate_n_x(n)
    h = np.array([[1.0, 1.0], [1.0, -1.0]], dtype=np.complex128) / np.sqrt(2.0)
    out = np.array([[1.0 + 0.0j]])
    for _ in range(n):
        out = np.kron(out, h)
    return out


def binary_phase_state(n: int, x: int, f: BitFunction) -> np.ndarray:
    """Prepare |psi_x^f> using f(y) and the bitwise inner product x dot y."""
    d = _validate_n_x(n, x)
    signs = _phase_signs(n, f)
    norm = 1.0 / np.sqrt(d)
    state = np.empty(d, dtype=np.complex128)
    for y in range(d):
        parity = (x & y).bit_count() & 1
        state[y] = norm * signs[y] * (-1.0 if parity else 1.0)
    return state


def decode_binary_phase_state(n: int, state: np.ndarray, f: BitFunction) -> np.ndarray:
    """Apply the honest inverse decoder H tensor n times U_f^dagger."""
    d = _validate_n_x(n)
    vector = np.asarray(state, dtype=np.complex128)
    if vector.shape != (d,):
        raise ValueError(f"state must have shape ({d},)")
    signs = _phase_signs(n, f)
    unphased = signs * vector  # U_f is Hermitian and U_f^{-1} = U_f.
    return hadamard_tensor(n) @ unphased


def decoded_probabilities(n: int, state: np.ndarray, f: BitFunction) -> np.ndarray:
    """Return computational-basis probabilities after honest decoding."""
    decoded = decode_binary_phase_state(n, state, f)
    probabilities = np.abs(decoded) ** 2
    total = float(probabilities.sum())
    if not np.isfinite(total) or total <= 0.0:
        raise ValueError("decoded state has invalid norm")
    return probabilities / total
