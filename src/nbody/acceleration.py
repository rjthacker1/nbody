import numpy as np


def calculate_accelerations(
    positions: np.ndarray, masses: np.ndarray, eps: float
) -> np.ndarray:
    positions = np.asarray(positions, dtype=np.float64)
    masses = np.asarray(masses, dtype=np.float64)
    eps = float(eps)
    if positions.ndim != 2 or positions.shape[1] != 3 or positions.shape[0] < 1:
        raise ValueError("positions must have shape (N, 3) with N >= 1")
    if masses.shape != (positions.shape[0],):
        raise ValueError("masses must have shape (N,)")
    if not np.isfinite(eps) or eps < 0.01:
        raise ValueError("eps must be finite and at least 0.01")
    if not np.all(np.isfinite(positions)) or not np.all(np.isfinite(masses)):
        raise ValueError("positions and masses must be finite")

    displacement = positions[np.newaxis, :, :] - positions[:, np.newaxis, :]
    distance_squared = np.sum(displacement * displacement, axis=2)
    denominator = np.power(distance_squared + eps * eps, 1.5)
    np.fill_diagonal(denominator, 1.0)
    weighted = masses[np.newaxis, :] / denominator
    accelerations = np.sum(weighted[:, :, np.newaxis] * displacement, axis=1)
    if not np.all(np.isfinite(accelerations)):
        raise ValueError("acceleration contains a non-finite result")
    return accelerations


def acceleration(
    positions: np.ndarray, eps: float = 0.01, masses: np.ndarray | None = None
) -> np.ndarray:
    positions = np.asarray(positions, dtype=np.float64)
    if masses is None:
        masses = np.full(positions.shape[0], 1.0 / positions.shape[0], dtype=np.float64)
    return calculate_accelerations(positions, masses, eps)


compute_accelerations = calculate_accelerations
get_acceleration = acceleration
