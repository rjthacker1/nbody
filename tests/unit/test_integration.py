import numpy as np

from nbody.integration import integrate


def test_nsteps_zero_preserves_state():
    positions = np.array([[1.0, 2.0, 3.0]])
    velocities = np.array([[4.0, 5.0, 6.0]])
    masses = np.array([1.0])
    new_positions, new_velocities = integrate(
        positions, velocities, masses, nsteps=0
    )
    assert np.array_equal(new_positions, positions)
    assert np.array_equal(new_velocities, velocities)


def test_single_particle_velocity_is_constant():
    positions = np.array([[1.0, 2.0, 3.0]])
    velocities = np.array([[4.0, 5.0, 6.0]])
    masses = np.array([1.0])
    new_positions, new_velocities = integrate(
        positions, velocities, masses, dt=0.01, nsteps=10
    )
    assert np.allclose(new_velocities, velocities)
    assert np.allclose(new_positions, positions + 10 * 0.01 * velocities)


def test_softened_two_body_leapfrog_converges_second_order():
    eps = 0.01
    radius = 1.0
    masses = np.array([0.5, 0.5])
    positions = np.array([[-radius / 2.0, 0.0, 0.0],
                          [radius / 2.0, 0.0, 0.0]])
    omega = np.sqrt(1.0 / ((radius ** 2 + eps ** 2) ** 1.5))
    velocities = np.array([[0.0, omega * radius / 2.0, 0.0],
                           [0.0, -omega * radius / 2.0, 0.0]])
    duration = 0.2

    errors = []
    for dt in (0.002, 0.001):
        result_positions, _ = integrate(
            positions, velocities, masses, eps=eps, dt=dt,
            nsteps=int(round(duration / dt))
        )
        angle = omega * duration
        expected = np.array([
            [-radius / 2.0 * np.cos(angle), radius / 2.0 * np.sin(angle), 0.0],
            [radius / 2.0 * np.cos(angle), -radius / 2.0 * np.sin(angle), 0.0],
        ])
        errors.append(np.linalg.norm(result_positions - expected))

    ratio = errors[0] / errors[1]
    assert 3.5 <= ratio <= 4.5
