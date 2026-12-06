import numpy as np

from nbody.energy import linear_momentum, relative_energy_error, total_energy
from nbody.integration import integrate
from nbody.particles import read_particles


def test_reference_fixture_acceptance():
    state = read_particles("tests/data/particles_list.dat")
    initial_energy = total_energy(
        state.positions, state.velocities, state.masses, eps=0.01
    )
    initial_momentum = linear_momentum(state.velocities, state.masses)

    positions, velocities = integrate(
        state.positions,
        state.velocities,
        state.masses,
        eps=0.01,
        dt=0.001,
        nsteps=100,
    )
    final_energy = total_energy(positions, velocities, state.masses, eps=0.01)
    final_momentum = linear_momentum(velocities, state.masses)

    assert len(positions) == len(state.positions) == 1000
    assert np.allclose(state.masses, np.full(1000, 0.001))
    assert np.linalg.norm(final_momentum - initial_momentum) <= 1e-12
    error = relative_energy_error(initial_energy, final_energy)
    assert error is not None
    assert error <= 1e-3
