from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import numpy as np


@dataclass(frozen=True)
class SimulationParameters:
    eps: float = 0.01
    dt: float = 0.001
    nsteps: int = 100


@dataclass
class ParticleState:
    positions: np.ndarray
    velocities: np.ndarray
    masses: np.ndarray
    count: int


def validate_parameters(eps: float, dt: float, nsteps: int) -> SimulationParameters:
    eps = float(eps)
    dt = float(dt)
    if not np.isfinite(eps) or eps < 0.01:
        raise ValueError("eps must be finite and at least 0.01")
    if not np.isfinite(dt) or dt <= 0:
        raise ValueError("dt must be finite and greater than zero")
    if isinstance(nsteps, bool) or not isinstance(nsteps, (int, np.integer)):
        raise ValueError("nsteps must be a non-negative integer")
    nsteps = int(nsteps)
    if nsteps < 0:
        raise ValueError("nsteps must be a non-negative integer")
    return SimulationParameters(eps=eps, dt=dt, nsteps=nsteps)


def validate_particle_state(
    positions: np.ndarray, velocities: np.ndarray, masses: np.ndarray | None = None
) -> ParticleState:
    positions = np.asarray(positions, dtype=np.float64)
    velocities = np.asarray(velocities, dtype=np.float64)
    if positions.ndim != 2 or positions.shape[1:] != (3,) or positions.shape[0] < 1:
        raise ValueError("positions must have shape (N, 3) with N >= 1")
    if velocities.shape != positions.shape:
        raise ValueError("velocities must have shape (N, 3)")
    if not np.all(np.isfinite(positions)) or not np.all(np.isfinite(velocities)):
        raise ValueError("particle positions and velocities must be finite")

    count = positions.shape[0]
    if masses is None:
        masses = np.full(count, 1.0 / count, dtype=np.float64)
    else:
        masses = np.asarray(masses, dtype=np.float64)
        if masses.shape != (count,) or not np.all(np.isfinite(masses)) or np.any(masses <= 0):
            raise ValueError("masses must contain one finite positive value per particle")
    return ParticleState(
        positions=positions.copy(),
        velocities=velocities.copy(),
        masses=masses.copy(),
        count=count,
    )


def read_particles(path: str | Path) -> ParticleState:
    path = Path(path)
    try:
        text = path.read_text(encoding="utf-8")
    except OSError as exc:
        raise ValueError(f"cannot read input file '{path}': {exc}") from exc
    if not text.strip():
        raise ValueError("input file contains no particle records")
    if any(not line.strip() for line in text.splitlines()):
        raise ValueError("input file contains a blank line")

    try:
        data = np.loadtxt(path, dtype=np.float64, ndmin=2)
    except (OSError, ValueError) as exc:
        raise ValueError(f"malformed particle input '{path}': {exc}") from exc
    if data.shape[1] != 6:
        raise ValueError("each particle record must contain exactly six values")
    return validate_particle_state(data[:, :3], data[:, 3:], masses=None)


def write_particles(path: str | Path, state: ParticleState) -> None:
    validate_particle_state(state.positions, state.velocities, state.masses)
    rows = np.concatenate((state.positions, state.velocities), axis=1)
    try:
        np.savetxt(path, rows, fmt="%.17e", delimiter=" ")
    except (OSError, ValueError) as exc:
        raise ValueError(f"cannot write output file '{path}': {exc}") from exc
