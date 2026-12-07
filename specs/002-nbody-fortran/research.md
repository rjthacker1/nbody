# Phase 0 Research: Independent GNU Fortran Implementation

## Language and precision

- **Decision**: Use Fortran 2008 source, `use, intrinsic :: iso_fortran_env, only: real64`,
  and `real(real64)` for all particle and parameter values.
- **Rationale**: This provides a portable 64-bit floating-point type and is supported by
  GNU Fortran 13.
- **Alternatives considered**: Default real is not guaranteed to be 64-bit; `kind(1d0)`
  is less explicit than `real64`.

## Direct-summation force implementation

- **Decision**: Use nested `i` and `j` loops with an explicit `i /= j` guard and Plummer
  denominator `(dx*dx + dy*dy + dz*dz + eps*eps)**1.5`.
- **Rationale**: It directly mirrors the specification and avoids ordering or allocation
  differences introduced by NumPy vectorization.
- **Alternatives considered**: Pairwise symmetric accumulation could improve operation
  symmetry but would require a careful force-sum implementation and can differ in floating
  point order from Python. Independent implementation is better exercised by matching
  the nested force formula directly.

## Leapfrog method

- **Decision**: Implement initial acceleration once, then for each step apply half-kick,
  drift, recompute acceleration, and full final velocity update.
- **Rationale**: This exactly implements kick-drift-kick and reuses the initial
  acceleration across the first step.
- **Alternatives considered**: Drift-kick-drift has equivalent symplectic properties but
  would create a different output staging point than the specification.

## CLI parsing

- **Decision**: Parse exactly two positional arguments followed by at most one occurrence
  of `--eps`, `--dt`, and `--nsteps` in any order.
- **Rationale**: Native Fortran argument parsing can enforce the contract without a
  dependency. Repeated options, unknown options, missing values, and malformed values
  produce stderr diagnostics and nonzero exit status.
- **Alternatives considered**: Parsing with shell scripts or Python wrappers would
  weaken independent implementation and add a runtime dependency.

## Input and output

- **Decision**: Read whitespace-separated records with list-directed Fortran input,
  validate exactly six values, and write 17 significant digits using
  `es26.17e3`-style formatted output.
- **Rationale**: This preserves row order and gives sufficient precision for AC4.
- **Alternatives considered**: Formatted fixed-width scientific output may not reproduce
  a consistent exponent width across gfortran configurations; scientific output with
  17 digits is explicit in the format string.

## Cross-language verification

- **Decision**: The pytest suite will run the Python and Fortran executables on the same
  reference fixture, then compare every position and velocity component to `1e-10`.
- **Rationale**: AC4 requires this tolerance across independent implementations.
- **Alternatives considered**: Comparing only energy or final momentum could hide
  component drift and is insufficient.
