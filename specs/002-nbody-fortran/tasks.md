# Tasks: Independent GNU Fortran N-Body Implementation

**Input**: Design documents from `/specs/002-nbody-fortran/`

**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/cli.md,
quickstart.md

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Create the independent Fortran source and build structure.

- [ ] T001 Create `fortran/src/` and `fortran/tests/` directories per
  `specs/002-nbody-fortran/plan.md`
- [ ] T002 Create `fortran/Makefile` for gfortran, module compilation, executable
  creation, test execution, and clean targets
- [ ] T003 [P] Configure Python cross-language test discovery for
  `tests/integration/test_fortran_cli.py`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Define validated shared Fortran types and I/O before user-story work.

**CRITICAL**: No user-story implementation can begin until this phase is complete.

- [ ] T004 Implement `ParticleState.count`, `ParticleState.positions`,
  `ParticleState.velocities`, and `ParticleState.masses` in
  `fortran/src/nbody_types.f90` with constraints from
  `specs/002-nbody-fortran/data-model.md`
- [ ] T005 Implement `SimulationParameters.eps`, `SimulationParameters.dt`, and
  `SimulationParameters.nsteps` validation in `fortran/src/nbody_types.f90`
  and `fortran/src/nbody.f90`, resolving canonical constraints in
  `specs/002-nbody-fortran/data-model.md`
- [ ] T006 [P] Implement whitespace input and 17-significant-digit output in
  `fortran/src/nbody_io.f90`
- [ ] T007 [P] Add Fortran test scaffolding in `fortran/tests/test_nbody.f90`
  for type constraints, malformed input, and parameter boundaries

**Checkpoint**: Shared Fortran types, validation, and I/O are ready.

---

## Phase 3: User Story 1 - Run an Independent Fortran Simulation (Priority: P1) MVP

**Goal**: Provide a standalone GNU Fortran CLI that reads the reference fixture,
uses direct-summation leapfrog dynamics, reports energy, writes final state, and agrees
with the Python implementation within AC4.

**Independent Test**: Build `fortran/nbody`, run it on
`tests/data/particles_list.dat`, verify reference conservation and CLI behavior, and
compare every final component against Python within `1e-10`.

### Tests for User Story 1

- [ ] T008 [P] [US1] Add Fortran force tests in `fortran/tests/test_nbody.f90`
  for N=1, zero separation, force symmetry, finite output, and requirements PR2-PR4
- [ ] T009 [P] [US1] Add Fortran energy tests in `fortran/tests/test_nbody.f90`
  for softened total energy, momentum, and AC5 zero-initial-energy behavior
- [ ] T010 [P] [US1] Add Fortran integration tests in `fortran/tests/test_nbody.f90`
  for nsteps=0, N=1 constant velocity, same-time forces, second-order convergence,
  and PR6-PR8
- [ ] T011 [P] [US1] Add Fortran CLI tests in
  `tests/integration/test_fortran_cli.py` for defaults, option ordering, repeated and
  unknown options, missing values, malformed files, non-finite input, I9, E1, and E2
- [ ] T012 [P] [US1] Add reference-fixture tests in
  `tests/integration/test_fortran_cli.py` for 1000 particles, AC1 relative energy,
  AC3 momentum, AT2 fixture compatibility, and 17-digit output I7
- [ ] T013 [P] [US1] Add cross-language comparison tests in
  `tests/integration/test_fortran_cli.py` for every final position and velocity
  component within AC4's `1e-10` tolerance
- [ ] T014 [P] [US1] Add softened two-body circular-orbit convergence coverage in
  `fortran/tests/test_nbody.f90` for AC2's 3.5–4.5 timestep-error ratio

### Implementation for User Story 1

- [ ] T015 [US1] Implement `ParticleState.positions`, `ParticleState.masses`, and
  `ParticleState.count` force-state handling in `fortran/src/nbody_forces.f90`,
  cited from `specs/002-nbody-fortran/data-model.md`
- [ ] T016 [US1] Implement float64 Plummer-softened direct summation in
  `fortran/src/nbody_forces.f90`, with no self-force and finite zero-separation behavior
- [ ] T017 [US1] Implement total energy, relative energy error, and linear momentum in
  `fortran/src/nbody_energy.f90`, using the derived quantities in
  `specs/002-nbody-fortran/data-model.md`
- [ ] T018 [US1] Implement kick-drift-kick leapfrog and exactly
  `SimulationParameters.nsteps` advancement in `fortran/src/nbody_integrate.f90`,
  resolving `nsteps >= 0` from `specs/002-nbody-fortran/data-model.md`
- [ ] T019 [US1] Implement native Fortran CLI parsing and repeated-option detection in
  `fortran/src/nbody.f90`, matching `specs/002-nbody-fortran/contracts/cli.md`
- [ ] T020 [US1] Implement input validation and final state output in
  `fortran/src/nbody.f90` and `fortran/src/nbody_io.f90`, preserving row count and I6
- [ ] T021 [US1] Report initial energy, final energy, and relative or undefined relative
  energy error in `fortran/src/nbody.f90`, satisfying I8 and AC5
- [ ] T022 [US1] Define Makefile build and test targets in `fortran/Makefile` for
  `nbody` and `test`

**Checkpoint**: The independent P1 Fortran CLI is independently runnable and testable.

---

## Phase 4: Polish & Cross-Cutting Concerns

**Purpose**: Complete cross-language validation and documentation.

- [ ] T023 [P] Build and run the complete Fortran test target with
  `make -C fortran test`
- [ ] T024 [P] Run `pytest tests/integration/test_fortran_cli.py`
- [ ] T025 [P] Run the quickstart fixture and verify 1000 finite output rows and 17-digit
  scientific values
- [ ] T026 [P] Verify final Python/Fortran agreement within `1e-10` for AC4
- [ ] T027 Run final AC1 and AC3 reference acceptance checks
- [ ] T028 Update `README.md` with GNU Fortran build and run instructions

---

## Dependencies & Execution Order

### Phase Dependencies

- **Phase 1 Setup**: No dependencies.
- **Phase 2 Foundational**: Depends on Setup completion and blocks all user-story work.
- **Phase 3 User Story 1**: Depends on the foundational phase.
- **Phase 4 Polish**: Depends on successful User Story 1 completion.

### User Story Dependencies

- **User Story 1 (P1)**: Independent after Phase 2; it is the complete MVP.

### Within User Story 1

- Write T008-T014 tests first and confirm they fail before implementation.
- Implement types and I/O before force, energy, and integration.
- Implement force and energy modules before leapfrog orchestration.
- Implement CLI parsing and output before cross-language comparison.
- Run Fortran and Python tests before polish.

---

## Parallel Execution Examples

### User Story 1

```text
T008 force tests
T009 energy tests
T010 integration tests
T011 CLI tests
T012 reference tests
T013 cross-language tests
T014 convergence test
```

All test tasks can be authored in parallel after Phase 2. Separate `nbody_forces.f90`,
`nbody_energy.f90`, and `nbody_integrate.f90` implementations can then proceed
independently, with CLI integration in `nbody.f90` afterward.

---

## Implementation Strategy

### MVP First

1. Complete Setup and Foundational phases.
2. Write and run P1 tests before implementation.
3. Implement the standalone Fortran CLI and numerical modules.
4. Build and run cross-language verification.
5. STOP and validate only after AC1, AC3, and AC4 pass.

### Incremental Delivery

The only priority-ranked story is P1. Deliver a standalone, testable Fortran executable
before final cross-language and documentation polish.

---

## Notes

- Tasks marked `[P]` touch independent files or can proceed independently.
- Every user-story task is labeled `[US1]`.
- Data-model constrained fields are cited explicitly in T004, T005, T015, T018, and T021.
- Tests reference requirement identifiers where available.
- Python implementation files remain unchanged except for cross-language pytest verification.
