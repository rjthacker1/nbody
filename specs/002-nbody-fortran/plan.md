# Implementation Plan: Independent GNU Fortran N-Body Implementation

**Branch**: `002-nbody-fortran` | **Date**: 2026-12-07 | **Spec**: [spec.md](./spec.md)

**Input**: Feature specification from `/specs/002-nbody-fortran/spec.md`

## Summary

Add an independently implemented GNU Fortran 2008 command-line N-body simulator
under `fortran/`. It will use `real(real64)`, direct O(N^2) Plummer-softened forces,
and kick-drift-kick leapfrog integration. The existing Python/NumPy implementation
remains unchanged and will serve as the cross-language oracle for the 1000-particle
fixture. Python pytest will drive compilation and CLI runs rather than replacing the
Fortran implementation.

## Technical Context

**Language/Version**: Modern Fortran 2008, compatible with GNU Fortran 13

**Primary Dependencies**: GNU Fortran/gfortran, GNU Make, pytest

**Storage**: Plain-text six-column particle input and output files

**Testing**: Fortran test executable plus pytest integration tests and Python-vs-Fortran
comparison

**Target Platform**: Linux command line with gfortran

**Project Type**: Separate command-line implementation in a repository subdirectory

**Performance Goals**: Complete 100 default timesteps for 1000 particles using direct
summation; no approximate force algorithms

**Constraints**: `real(real64)` throughout; C-style 17-significant-digit output;
eps >= 0.01, dt > 0, nsteps >= 0, one executable per specification invocation

**Scale/Scope**: One-particle through 1000-particle reference runs; no adaptive
timesteps, parallelization, collisions, periodic boundaries, or visualization

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- **Physical integration**: Pass. Fortran uses the same kick-drift-kick leapfrog
  method and Plummer-softened force equations.
- **Reproducibility**: Pass. The CLI, fixtures, units, default parameters, and
  float64 types remain explicit. Deterministic nested loops avoid parallel reduction
  order differences.
- **Test-first verification**: Pass. Compilation, unit-style Fortran tests, pytest CLI
  tests, fixture conservation tests, and cross-language comparison are planned.
- **Educational design**: Pass. Separate modules isolate types, I/O, forces, energy,
  integration, CLI, and tests.
- **Small compatible changes**: Pass. The existing Python implementation is retained.
  Only a new `fortran/` area and cross-language test paths are added.

**Post-design re-check**: Pass. The data model and CLI contract preserve the original
format and numerical acceptance thresholds. No constitution violation or unresolved
clarification remains.

## Research Decisions

See [research.md](./research.md). No unresolved specification clarifications remain.

## Project Structure

### Documentation (this feature)

```text
specs/002-nbody-fortran/
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/
│   └── cli.md
└── tasks.md
```

### Independent Fortran implementation

```text
fortran/
├── Makefile
├── src/
│   ├── nbody_types.f90
│   ├── nbody_io.f90
│   ├── nbody_forces.f90
│   ├── nbody_energy.f90
│   ├── nbody_integrate.f90
│   └── nbody.f90
└── tests/
    └── test_nbody.f90

tests/
└── integration/
    └── test_fortran_cli.py
```

**Structure Decision**: Keep the Fortran implementation in a dedicated `fortran/`
subtree with a Makefile and module-per-concern layout. Preserve `src/nbody/` and
`tests/` as the Python implementation. A pytest comparison test invokes both binaries
and requires every final position and velocity component within `1e-10`.

## Complexity Tracking

No constitution violations require an exception.
