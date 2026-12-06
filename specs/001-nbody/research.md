# Phase 0 Research: Python N-Body Implementation

## NumPy direct-summation force evaluation

- **Decision**: Implement acceleration with NumPy float64 broadcasting:
  `delta = positions[None, :, :] - positions[:, None, :]`,
  softened inverse cubic distance, and equal-mass weighted summation.
- **Rationale**: This directly expresses the specification and is vectorized. The
  diagonal is set to zero so a particle cannot accelerate itself.
- **Alternatives considered**: Python nested loops are slower and less idiomatic;
  approximate or tree algorithms conflict with direct summation and are non-goals.

## Pairwise force symmetry

- **Decision**: Set the diagonal of the displacement matrix to zero and test equal
  and opposite pair forces.
- **Rationale**: The expression `r_j - r_i` makes opposite particle pairs cancel.
  Equal masses and shared floating-point operations preserve momentum to numerical precision.
- **Alternatives considered**: Storing a separate pair table adds complexity without
  reducing the O(N^2) cost for this particle count.

## Leapfrog method

- **Decision**: Implement kick-drift-kick with two accelerations per timestep.
- **Rationale**: It is second-order accurate, time reversible, and appropriate for
  long-duration orbital simulation as required by the constitution.
- **Alternatives considered**: Euler is first-order and has poor secular behavior;
  higher-order Runge-Kutta methods require more force evaluations and offer no required benefit.

## CLI and file format

- **Decision**: Use `argparse` with explicit repeated-option validation and
  `numpy.loadtxt`/`numpy.savetxt` for the fixed six-column format.
- **Rationale**: NumPy provides float64 parsing and 17-digit scientific output support,
  while standard argument parsing gives consistent diagnostics and exit statuses.
- **Alternatives considered**: A hand-written parser would duplicate established option
  behavior; CSV tools impose an unnecessary header or dialect.

## Validation strategy

- **Decision**: Validate shape, finite values, eps, dt, nsteps, input accessibility,
  output writability, and every computed result.
- **Rationale**: These checks satisfy E1 and E2 and prevent silent contamination from
  malformed or non-finite data.
- **Alternatives considered**: Deferring validation to NumPy or the OS would produce
  inconsistent diagnostics and could fail silently in library use.
