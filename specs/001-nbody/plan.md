# Implementation Plan: Direct-Summation N-Body Simulation

**Branch**: `001-nbody` | **Date**: 2026-12-06 | **Spec**: [spec.md](./spec.md)

**Input**: Feature specification from `/specs/001-nbody/spec.md`

## Summary

Implement a deterministic command-line N-body simulator in Python using NumPy for
double-precision direct-summation forces and kick-drift-kick leapfrog integration.
The implementation will read and write the specified six-column text format, reject
invalid invocation and numerical input, and provide testable library functions for
acceleration, leapfrog advancement, and total energy.

## Technical Context

**Language/Version**: Python 3.11 or newer

**Primary Dependencies**: NumPy, pytest

**Storage**: Plain-text particle input and output files

**Testing**: pytest with unit, numerical, fixture, and CLI integration coverage

**Target Platform**: Linux, macOS, or Windows command line

**Project Type**: Single-package command-line scientific simulation

**Performance Goals**: Complete 100 default timesteps for the 1000-particle reference
fixture on a development workstation without approximate force algorithms

**Constraints**: Direct O(N^2) force evaluation; float64 throughout; eps at least 0.01;
dimensionless G = 1 and equal particle mass m = 1/N

**Scale/Scope**: One-particle through 1000-particle reference runs; no adaptive timestep,
parallelization, collisions, periodic boundaries, or visualization

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- **Physical integration**: Pass. The design uses kick-drift-kick leapfrog and
  Plummer-softened forces, and exposes conservation and convergence checks.
- **Reproducibility**: Pass. CLI defaults and input parameters are explicit; float64
  NumPy operations and fixed fixture data define the numerical run.
- **Test-first verification**: Pass. The planned pytest suite includes analytic,
  conservation, convergence, fixture, validation, and CLI cases.
- **Educational design**: Pass. Force, energy, integration, I/O, and CLI responsibilities
  are separated into small modules.
- **Small compatible changes**: Pass. There is no existing implementation or public API
  to break; the plan isolates an initial minimal surface.

**Post-design re-check**: Pass. The data model, CLI contract, and quickstart contain
testable mappings for every mandatory behavior, numerical invariant, and acceptance
criterion. No complexity exception or unresolved clarification remains.

## Research Decisions

See [research.md](./research.md). No unresolved specification clarifications remain.

## Project Structure

### Documentation (this feature)

```text
specs/001-nbody/
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/
│   └── cli.md
└── tasks.md
```

### Source Code (repository root)

```text
src/
└── nbody/
    ├── __init__.py
    ├── __main__.py
    ├── acceleration.py
    ├── cli.py
    ├── energy.py
    ├── integration.py
    └── particles.py

tests/
├── unit/
│   ├── test_acceleration.py
│   ├── test_energy.py
│   └── test_integration.py
└── integration/
    ├── test_cli.py
    └── test_reference.py

pyproject.toml
```

**Structure Decision**: Use a small installable `nbody` Python package with a
module entry point. Public numerical functions live below `src/nbody/`, while pytest
tests verify units and command-line behavior. This is sufficient for the educational
library-plus-CLI scope and avoids framework or service complexity.

## Complexity Tracking

No constitution violations require an exception.
