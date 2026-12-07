# Data Model

## ParticleState

The Fortran derived type mirrors the Python `ParticleState`.

```fortran
type, public :: particle_state_t
    integer :: count
    real(real64), allocatable :: positions(:,:)
    real(real64), allocatable :: velocities(:,:)
    real(real64), allocatable :: masses(:)
end type particle_state_t
```

Canonical constraints:

| Field | Fortran representation | Constraint |
|---|---|---|
| `count` | `integer` | `count >= 1` |
| `positions` | `real(real64)`, shape `(3,count)` | Every value finite |
| `velocities` | `real(real64)`, shape `(3,count)` | Every value finite |
| `masses` | `real(real64)`, shape `(count)` | Equal `1/count`, positive |

Fortran column-major layout stores the three spatial components first:
`positions(1:3,i)`. Input rows remain `x y z vx vy vz`.

## SimulationParameters

```fortran
type, public :: simulation_parameters_t
    real(real64) :: eps = 0.01_real64
    real(real64) :: dt = 0.001_real64
    integer :: nsteps = 100
end type
```

Constraints: eps >= 0.01 and finite, dt > 0 and finite, nsteps >= 0.

## Derived Quantities

- Acceleration: `real(real64), allocatable :: accelerations(3,count)`, finite,
  no self-force, and equal/opposite pair momentum subject to rounding.
- Total energy: kinetic minus pairwise softened potential, with no diagonal
  self-potential.
- Linear momentum: sum of `mass * velocity` over all particles.
- Relative energy error: `abs(final-initial)/abs(initial)` unless initial energy is zero,
  in which case it is undefined.

## State Transitions

1. Parse and validate two file paths and optional parameters.
2. Allocate and read `ParticleState`.
3. Construct equal masses `1/count`.
4. Calculate initial acceleration and energy.
5. Advance exactly `nsteps` with same-time force evaluations.
6. Calculate final energy and momentum.
7. Validate all results and write final state before success reporting.
