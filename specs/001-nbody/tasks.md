# Tasks: Direct-Summation N-Body Simulation

**Input**: Design documents from `/specs/001-nbody/`

**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/cli.md,
quickstart.md

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Create the Python package and test configuration.

- [ ] T001 Create the package directories `src/nbody/` and `tests/{unit,integration}/`
  per the project structure in `specs/001-nbody/plan.md`
- [ ] T002 Create `pyproject.toml` with Python 3.11+, NumPy and pytest configuration,
  src-layout packaging, and `nbody` console entry point
- [ ] T003 [P] Add package metadata and exports in `src/nbody/__init__.py`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Implement shared validation and particle-state infrastructure required
by every user-story behavior.

**CRITICAL**: No user-story implementation can begin until this phase is complete.

- [ ] T004 Implement particle parsing and validation in `src/nbody/particles.py`,
  resolving `ParticleState.positions`, `ParticleState.velocities`,
  `ParticleState.masses`, and `ParticleState.count` constraints from
  `specs/001-nbody/data-model.md`
- [ ] T005 Implement shared numerical validation for finite float64 arrays and
  `SimulationParameters.eps`, `SimulationParameters.dt`, and
  `SimulationParameters.nsteps` in `src/nbody/particles.py`
- [ ] T006 [P] Add unit tests for valid and malformed particle records in
  `tests/unit/test_particles.py`, referencing requirements B1 and E1
- [ ] T007 [P] Add unit tests for parameter boundaries in
  `tests/unit/test_particles.py`, covering eps >= 0.01, dt > 0, nsteps >= 0,
  and finite values

**Checkpoint**: Shared state and validation are ready.

---

## Phase 3: User Story 1 - Run a Direct-Summation Leapfrog Simulation (Priority: P1)
MVP

**Goal**: Provide a command-line N-body simulation that reads the reference particle
format, computes softened direct-summation forces, advances with kick-drift-kick
leapfrog, validates results, writes final particle state, and reports energy.

**Independent Test**: Run the fixture through `python -m nbody` and verify output shape,
precision, particle count, momentum, energy, CLI errors, and reference-state invariants
from `specs/001-nbody/quickstart.md`.

### Tests for User Story 1

- [ ] T008 [P] [US1] Add acceleration tests in `tests/unit/test_acceleration.py`
  for N=1, zero separation, force symmetry, finite results, and requirement IDs
  PR2, PR3, PR4, and B2
- [ ] T009 [P] [US1] Add energy tests in `tests/unit/test_energy.py` for kinetic,
  potential, softened total energy, linear momentum, and AC5 zero-initial-energy behavior
- [ ] T010 [P] [US1] Add leapfrog tests in `tests/unit/test_integration.py` for exact
  nsteps=0 state preservation, N=1 constant velocity, second-order convergence, and
  requirements PR7, PR8, PR6, AC2
- [ ] T011 [P] [US1] Add CLI contract tests in `tests/integration/test_cli.py` for
  defaults, option ordering, repeated and unknown options, missing values, malformed
  files, non-finite input, and requirements I9, E1, E2
- [ ] T012 [P] [US1] Add reference-fixture tests in
  `tests/integration/test_reference.py` for 1000-particle evolution, particle and mass
  conservation, momentum AC3, relative energy AC1, and AT2 fixture compatibility
- [ ] T013 [P] [US1] Add output-format tests in `tests/integration/test_cli.py`
  for identical particle order and at least 17 significant decimal digits as required
  by I6 and I7

### Implementation for User Story 1

- [ ] T014 [US1] Implement float64 Plummer-softened direct-summation acceleration in
  `src/nbody/acceleration.py`, maintaining the `ParticleState.positions` and equal-mass
  constraints from `specs/001-nbody/data-model.md`
- [ ] T015 [US1] Implement total energy, relative energy error, and linear momentum in
  `src/nbody/energy.py`, following `Derived Quantities` in
  `specs/001-nbody/data-model.md`
- [ ] T016 [US1] Implement kick-drift-kick leapfrog and exactly-`nsteps` advancement in
  `src/nbody/integration.py`, using finite float64 state validation
- [ ] T017 [US1] Implement CLI parsing and repeated-option detection in
  `src/nbody/cli.py`, satisfying the argument and exit-status contract in
  `specs/001-nbody/contracts/cli.md`
- [ ] T018 [US1] Implement input/output orchestration and 17-digit scientific output in
  `src/nbody/cli.py`, preserving row count and particle order
- [ ] T019 [US1] Add module entry point and console invocation in `src/nbody/__main__.py`
  and `pyproject.toml`
- [ ] T020 [US1] Report initial energy, final energy, and relative or undefined relative
  energy error as specified by I8 and AC5 in `src/nbody/cli.py`

**Checkpoint**: The complete P1 CLI simulation is independently runnable and testable.

---

## Phase 4: Polish & Cross-Cutting Concerns

**Purpose**: Complete validation and documentation across all implemented behavior.

- [ ] T021 [P] Run the full pytest suite and resolve failures in `tests/`
- [ ] T022 [P] Run the quickstart reference command and compare output shape and precision
  against `specs/001-nbody/quickstart.md`
- [ ] T023 [P] Verify all mandatory requirement identifiers are represented in
  `tests/unit/` and `tests/integration/`
- [ ] T024 Add a concise usage section to `README.md` with the CLI invocation and default
  parameters from `specs/001-nbody/contracts/cli.md`
- [ ] T025 Run final numerical acceptance checks for AC1 and AC3 using
  `tests/data/particles_list.dat`

---

## Dependencies & Execution Order

### Phase Dependencies

- **Phase 1 Setup**: No dependencies.
- **Phase 2 Foundational**: Depends on Setup completion and blocks all user-story work.
- **Phase 3 User Story 1**: Depends on the foundational phase.
- **Phase 4 Polish**: Depends on successful completion of User Story 1.

### User Story Dependencies

- **User Story 1 (P1)**: Independent after Phase 2; it is the MVP and the only
  user story in this specification.

### Within User Story 1

- Write tests T008-T013 first and confirm they fail before implementation.
- Implement foundational particle validation before acceleration and integration.
- Implement acceleration and energy before leapfrog orchestration.
- Implement CLI parsing before module entry-point integration.
- Run User Story 1 tests before polishing.

---

## Parallel Execution Examples

### User Story 1

```text
T008 acceleration tests
T009 energy tests
T010 leapfrog tests
T011 CLI tests
T012 reference-fixture tests
T013 output-format tests
```

All test-file groups can be authored in parallel after Phase 2. `T014-T016` can then
begin independently in their separate modules; `T017-T020` integrate those modules
through the CLI.

---

## Implementation Strategy

### MVP First

1. Complete Phase 1: Setup.
2. Complete Phase 2: Foundational.
3. Write and run Phase 3 tests before implementing the P1 behavior.
4. Implement and validate User Story 1 end-to-end.
5. STOP and validate the quickstart command independently.

### Incremental Delivery

The only priority-ranked story is P1, so the MVP is the complete CLI N-body simulation.
No later story phases are required. Cross-cutting Polish follows only after P1 passes.

---

## Notes

- Tasks marked `[P]` touch independent files or can proceed independently.
- Every task in the user-story phase is labeled `[US1]`.
- Data-model field constraints are cited by T004, T005, T014, T015, and T016.
- Tests reference the requirement identifiers they verify.
- The implementation uses NumPy float64 and direct O(N^2) summation; approximate
  algorithms and adaptive timesteps are excluded.
