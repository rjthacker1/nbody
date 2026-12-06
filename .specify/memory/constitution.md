<!--
Sync Impact Report:
- Version change: none -> 1.0.0
- Modified principles: none -> I-V
- Added sections: Additional Constraints; Development Workflow
- Removed sections: none
- Deferred: RATIFICATION_DATE requires the project adoption date
-->
# nbody Constitution

## Core Principles

### I. Physically Meaningful Integration

The simulation MUST preserve the physical invariants relevant to its documented model,
including momentum and, within the stated force softening and timestep regime, total
energy. New integrators or force models MUST state their conservation properties and
their expected numerical limitations. Leapfrog or another explicitly justified symplectic
method MUST be used for long-duration orbital integrations because it limits secular
energy drift.

### II. Deterministic and Reproducible Results

Every run MUST report or accept the parameters needed to reproduce its state: particle
count, initial conditions, gravitational constant or units, timestep, force softening,
and end time or iteration count. Identical inputs and configuration MUST produce identical
numerical output when run on the same platform. Parallel implementations MUST preserve
the documented result ordering and testable numerical tolerances.

### III. Test-First Scientific Verification

Correctness work MUST start with a failing test that captures the required behavior.
Tests MUST cover known analytic solutions, conservation checks, timestep convergence,
fixture compatibility, and both small and statistically representative particle sets.
The existing particle fixture under `tests/data/particles_list.dat` MUST remain readable
unless a breaking format change is explicitly governed and migrated.

### IV. Clear Educational Design

Implementations MUST prioritize understandable structure, explicit units or dimensionless
conventions, and concise documentation of equations and assumptions. Public interfaces
MUST separate physical data, force computation, integration, and output so that each
concept can be taught and tested independently. Clever optimizations MUST NOT obscure
correctness or replace explanation in the relevant documentation.

### V. Small, Validated, Compatible Changes

Changes MUST be the smallest complete change that satisfies the requirement. Public input
formats, command-line behavior, and numerical APIs MUST remain backward compatible by
default. A breaking change MUST include a migration path and a documented major-version
update. Dependencies MUST be justified, pinned or version-bounded, and removed when they
are no longer needed.

## Additional Constraints

The project MUST treat particle data as physical input rather than executable content,
validate dimensional consistency and malformed records, and reject invalid timesteps,
non-finite values, or unsupported units. Numerical comparisons MUST use documented
absolute or relative tolerances rather than exact floating-point equality. Any implementation
language or runtime MUST provide deterministic file handling and enough precision for the
project's documented examples.

## Development Workflow

Specifications MUST precede implementation and MUST define observable success criteria.
Plans MUST identify verification fixtures and tolerance policies before code changes begin.
Code review MUST verify physical assumptions, reproducibility, test coverage, compatibility,
and adherence to the scope in the approved specification. Merging is permitted only after
focused tests pass and the final diff contains no unrelated changes.

## Governance

This constitution supersedes informal project practices. Amendments require an updated
constitution, a Sync Impact Report, an incremented semantic version, and review of affected
templates or workflows. A MAJOR version is required for incompatible governance or principle
removals; a MINOR version is required for a new or materially expanded principle or section;
a PATCH version is required for clarification or non-semantic refinement.

All specifications, plans, tasks, reviews, and implementations MUST verify compliance with
these principles. Non-testable or exceptional behavior MUST be documented with its rationale
and an owner responsible for follow-up.

**Version**: 1.0.0 | **Ratified**: 2026-12-06 |
**Last Amended**: 2026-12-06
