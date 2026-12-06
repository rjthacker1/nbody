import numpy as np


def total_energy(
    positions: np.ndarray, velocities: np.ndarray, masses: np.ndarray, eps: float
) -> float:
    positions = np.asarray(positions, dtype=np.float64)
    velocities = np.asarray(velocities, dtype=np.float64)
    masses = np.asarray(masses, dtype=np.float64)
    eps = float(eps)
    if positions.shape != velocities.shape or positions.ndim != 2 or positions.shape[1] != 3:
        raise ValueError("positions and velocities must have shape (N, 3)")
    if masses.shape != (positions.shape[0],):
        raise ValueError("masses must have shape (N,)")
    if not np.isfinite(eps) or eps < 0.01:
        raise ValueError("eps must be finite and at least 0.01")
    if not np.all(np.isfinite(positions)) or not np.all(np.isfinite(velocities)):
        raise ValueError("positions and velocities must be finite")

    kinetic = 0.5 * np.sum(
        masses[:, np.newaxis] * velocities * velocities
    )
    displacement = positions[:, np.newaxis, :] - positions[np.newaxis, :, :]
    distance_squared = np.sum(displacement * displacement, axis=2)
    potential_matrix = masses[:, np.newaxis] * masses[np.newaxis, :] / np.sqrt(
        distance_squared + eps * eps
    )
    if positions.shape[0] > 1:
        potential = np.sum(np.triu(potential_matrix, k=1))
    else:
        potential = 0.0
    energy = kinetic - potential
    if not np.isfinite(energy):
        raise ValueError("total energy contains a non-finite result")
    return float(energy)


def linear_momentum(velocities: np.ndarray, masses: np.ndarray) -> np.ndarray:
    velocities = np.asarray(velocities, dtype=np.float64)
    masses = np.asarray(masses, dtype=np.float64)
    if velocities.ndim != 2 or velocities.shape[1] != 3:
        raise ValueError("velocities must have shape (N, 3)")
    if masses.shape != (velocities.shape[0],):
        raise ValueError("masses must have shape (N,)")
    momentum = np.sum(masses[:, np.newaxis] * velocities, axis=0)
    if not np.all(np.isfinite(momentum)):
        raise ValueError("momentum contains a non-finite result")
    return momentum


def relative_energy_error(initial_energy: float, final_energy: float) -> float | None:
    initial_energy = float(initial_energy)
    final_energy = float(final_energy)
    if not np.isfinite(initial_energy) or not np.isfinite(final_energy):
        raise ValueError("energies must be finite")
    if initial_energy == 0.0:
        return None
    return abs(final_energy - initial_energy) / abs(initial_energy)


calculate_total_energy = total_energy
