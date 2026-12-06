import numpy as np
import pytest

from nbody.acceleration import acceleration


def test_single_particle_acceleration_is_zero():
    result = acceleration(np.array([[1.0, 2.0, 3.0]]))
    assert np.array_equal(result, np.zeros((1, 3)))


def test_zero_separation_is_finite():
    positions = np.array([[0.0, 0.0, 0.0], [0.0, 0.0, 0.0]])
    result = acceleration(positions)
    assert np.all(np.isfinite(result))
    assert np.allclose(result, 0.0)


def test_pairwise_forces_are_equal_and_opposite():
    positions = np.array([[-1.0, 0.0, 0.0], [1.0, 0.0, 0.0]])
    result = acceleration(positions)
    forces = 0.5 * result
    assert np.allclose(forces[0] + forces[1], 0.0)
