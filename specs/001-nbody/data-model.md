# Data Model

## ParticleState

The primary state consists of NumPy arrays with shape `(N, 3)`.

| Field | Type | Units | Constraints |
|---|---|---|---|
| `positions` | `numpy.float64`, shape `(N, 3)` | Dimensionless | Finite |
| `velocities` | `numpy.float64`, shape `(N, 3)` | Dimensionless | Finite |
| `masses` | `numpy.float64`, shape `(N,)` | Dimensionless | Equal to `1/N`; positive |
| `count` | Python `int` | Dimensionless | `N >= 1` |

The in-memory representation is derived from one input row per particle:
`x y z vx vy vz`.

## SimulationParameters

| Field | Type | Default | Constraint |
|---|---|---|---|
| `eps` | `numpy.float64` | `0.01` | `eps >= 0.01` and finite |
| `dt` | `numpy.float64` | `0.001` | `dt > 0` and finite |
| `nsteps` | `int` | `100` | `nsteps >= 0` |

`G = 1` and the equal particle mass `m = 1/N` are constants rather than user options.

## Derived Quantities

### Acceleration

`accelerations` is an `(N, 3)` float64 array satisfying:

- finite values for finite particle states;
- zero for `N = 1`;
- pairwise equal and opposite forces subject to floating-point precision.

### Total Energy

The total energy is kinetic minus softened potential energy:

`0.5 * sum(masses * dot(velocity, velocity))`
minus
`sum(i < j) masses[i] * masses[j] / sqrt(distance^2 + eps^2)`.

The relative energy error is `abs(E_final - E_initial) / abs(E_initial)` when
`E_initial != 0`. It is reported as undefined when `E_initial == 0`.

### Total Linear Momentum

The momentum is `sum(masses[:, None] * velocities, axis=0)`.

## State Transitions

1. Parse and validate an input file into `ParticleState`.
2. Construct equal masses.
3. Calculate initial energy and momentum.
4. Advance exactly `nsteps` times using half-kick, drift, acceleration recalculation,
   and half-kick.
5. Validate and serialize the final positions and velocities.
6. Calculate and report final energy and the relative energy error.
