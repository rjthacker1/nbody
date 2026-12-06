from .acceleration import calculate_accelerations
from .particles import validate_particle_state

import numpy as np


def leapfrog_step(
    positions: np.ndarray,
    velocities: np.ndarray,
    masses: np.ndarray,
    dt: float,
    eps: float,
) -> tuple[np.ndarray, np.ndarray]:
    state = validate_particle_state(positions, velocities, masses)
    dt = float(dt)
    eps = float(eps)
    if not np.isfinite(dt) or dt <= 0:
        raise ValueError("dt must be finite and greater than zero")
    if not np.isfinite(eps) or eps < 0.01:
        raise ValueError("eps must be finite and at least 0.01")

    acceleration = calculate_accelerations(state.positions, state.masses, eps)
    half_velocity = state.velocities + 0.5 * dt * acceleration
    new_positions = state.positions + dt * half_velocity
    if not np.all(np.isfinite(new_positions)):
        raise ValueError("integration produced non-finite positions")

    new_acceleration = calculate_accelerations(new_positions, state.masses, eps)
    new_velocities = half_velocity + 0.5 * dt * new_acceleration
    if not np.all(np.isfinite(new_velocities)):
        raise ValueError("integration produced non-finite velocities")
    return new_positions, new_velocities


def integrate(
    positions: np.ndarray,
    velocities: np.ndarray,
    masses: np.ndarray,
    eps: float = 0.01,
    dt: float = 0.001,
    nsteps: int = 100,
) -> tuple[np.ndarray, np.ndarray]:
    state = validate_particle_state(positions, velocities, masses)
    dt = float(dt)
    eps = float(eps)
    if isinstance(nsteps, bool) or not isinstance(nsteps, (int, np.integer)):
        raise ValueError("nsteps must be a non-negative integer")
    nsteps = int(nsteps)
    if not np.isfinite(dt) or dt <= 0:
        raise ValueError("dt must be finite and greater than zero")
    if not np.isfinite(eps) or eps < 0.01:
        raise ValueError("eps must be finite and at least 0.01")
    if nsteps < 0:
        raise ValueError("nsteps must be a non-negative integer")

    new_positions = state.positions.copy()
    new_velocities = state.velocities.copy()
    for _ in range(nsteps):
        new_positions, new_velocities = leapfrog_step(
            new_positions, new_velocities, state.masses, dt, eps
        )
    return new_positions, new_velocities


kick_drift_kick = leapfrog_step
