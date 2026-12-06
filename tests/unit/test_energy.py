import numpy as np

from nbody.energy import linear_momentum, relative_energy_error, total_energy


def test_single_particle_energy_is_zero():
    positions = np.array([[0.0, 0.0, 0.0]])
    velocities = np.array([[1.0, 2.0, 3.0]])
    masses = np.array([1.0])
    assert np.isclose(total_energy(positions, velocities, masses, 0.01), 7.0)
    assert np.array_equal(linear_momentum(velocities, masses), np.array([1.0, 2.0, 3.0]))


def test_relative_energy_error_handles_zero_initial_energy():
    assert relative_energy_error(0.0, 1.0) is None
