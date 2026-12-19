import numpy as np
import pytest

from phantom.states import (
    binary_phase_state,
    decode_binary_phase_state,
    decoded_probabilities,
    hadamard_tensor,
)


def test_hadamard_tensor_is_unitary_for_small_n():
    for n in range(4):
        h = hadamard_tensor(n)
        eye = np.eye(1 << n)
        assert np.allclose(h.conj().T @ h, eye, atol=1e-12)


def test_binary_phase_states_are_normalized_and_orthogonal():
    def f(y: int) -> int:
        return (y * 3 + y.bit_count()) & 1

    for n in range(4):
        states = [binary_phase_state(n, x, f) for x in range(1 << n)]
        gram = np.array([[np.vdot(a, b) for b in states] for a in states])
        assert np.allclose(gram, np.eye(1 << n), atol=1e-12)


def test_honest_decoder_recovers_every_message_for_small_n():
    def f(y: int) -> int:
        return (y ^ (y >> 1)).bit_count() & 1

    for n in range(4):
        for x in range(1 << n):
            encoded = binary_phase_state(n, x, f)
            decoded = decode_binary_phase_state(n, encoded, f)
            target = np.zeros(1 << n, dtype=np.complex128)
            target[x] = 1.0
            assert np.allclose(decoded, target, atol=1e-12)
            probabilities = decoded_probabilities(n, encoded, f)
            assert np.isclose(probabilities[x], 1.0, atol=1e-12)


def test_rejects_non_bit_function():
    with pytest.raises(ValueError):
        binary_phase_state(1, 0, lambda y: 2)


def test_rejects_invalid_message_and_state_dimension():
    with pytest.raises(ValueError):
        binary_phase_state(2, 4, lambda y: 0)
    with pytest.raises(ValueError):
        decode_binary_phase_state(2, np.ones(3), lambda y: 0)
