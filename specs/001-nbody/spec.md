# Direct-Summation N-Body Simulation

Version: 0.2.0

## Purpose

P1  Evolve an isolated system of gravitationally interacting particles using direct summation and leapfrog integration. The program is invoked from the command line and is intended to demonstrate scientific computing and specification-driven development across programming languages.

## Interface

I1  Dimensionless units are used throughout, with G = 1 and total mass M = 1.

I2  Simulation parameters:

| Name   | Type    | Shape  | Default   |
|--------|---------|--------|-----------|
| N      | Integer | Scalar | 1000      |
| r      | Float64 | (N,3)  | From file |
| v      | Float64 | (N,3)  | From file |
| m      | Float64 | Scalar | 1/N       |
| eps    | Float64 | Scalar | 0.01      |
| dt     | Float64 | Scalar | 0.001     |
| nsteps | Integer | Scalar | 100       |

Constraints: N >= 1, eps >= 0.01, dt > 0, nsteps >= 0.

I3  The input is a whitespace-separated text file, without a header, containing one particle per line:

```
x y z vx vy vz
```

I4  N is determined from the number of particle records.

I5  Reference initial conditions consist of 1000 particles sampled uniformly within a unit sphere centred on the origin, with zero initial velocities.

I6  The output file has the same format and particle order as the input.

I7  Output values retain at least 17 significant decimal digits of precision.

I8  Report initial and final total energy and relative energy error.

I9  The program is invoked as:

```
nbody INPUT_FILE OUTPUT_FILE [--eps EPS] [--dt DT] [--nsteps NSTEPS]
```

The two file arguments are required. Each option may appear at most once, in any order, and takes the default in I2 when omitted. N and m are not options: N comes from the input file (I4) and m = 1/N. Unknown options, repeated options and missing values are invalid parameters (E1).

## Behaviour (MUST)

B1  Read initial positions and velocities from the input file.

B2  Calculate gravitational accelerations using direct summation with Plummer softening:

```
a_i = sum[j] m (r_j - r_i) / (|r_j - r_i|^2 + eps^2)^(3/2)
```

The j = i term is identically zero because eps > 0.

B3  Advance the system using kick-drift-kick leapfrog, with a_0 calculated from the initial positions:

```
v_(n+1/2) = v_n + 0.5 dt a_n
r_(n+1)   = r_n + dt v_(n+1/2)
a_(n+1)   = acceleration(r_(n+1))
v_(n+1)   = v_(n+1/2) + 0.5 dt a_(n+1)
```

B4  Each force evaluation uses positions at the same time.

B5  Perform exactly nsteps timesteps.

B6  Calculate total energy:

```
E = 0.5 sum[i] m |v_i|^2 - sum[i < j] m^2 / sqrt(|r_i - r_j|^2 + eps^2)
```

B7  Use double-precision arithmetic.

B8  Write the final particle state.

## Errors (MUST)

E1  Reject invalid parameters, malformed or inaccessible files, and non-finite input or results.

E2  Report errors with an informative diagnostic and nonzero exit status.

E3  Never fail silently.

## Properties (MUST)

PR1  Particle number and masses remain constant.

PR2  No particle exerts a force on itself.

PR3  Pairwise forces are equal and opposite.

PR4  Forces remain finite at zero separation.

PR5  Total linear momentum is conserved to numerical precision.

PR6  The integrator is second-order accurate in time.

PR7  For N = 1, velocity remains constant.

PR8  For nsteps = 0, the particle state is unchanged.

## Accuracy (MUST)

AC1  For the reference simulation:

```
|E_final - E_initial| / |E_initial| <= 1e-3
```

AC2  For a softened two-body circular orbit, halving dt reduces the position error relative to the analytical solution by a factor between 3.5 and 4.5 in the convergence regime.

AC3  For the reference simulation:

```
|P_final - P_initial| <= 1e-12
```

where P = sum[i] m v_i and |P| is the Euclidean norm.

AC4  Independent implementations agree to an absolute tolerance of 1e-10 in every final position and velocity component.

AC5  Relative energy error is undefined if E_initial = 0.

## Non-goals

NG1  Adaptive timesteps, approximate force algorithms, parallelization, collisions, periodic boundaries, initial-condition generation and visualization.

## Acceptance (MUST)

AT1  All applicable acceptance tests pass using the test command defined in plan.md.

AT2  All implementations use the same reference initial-condition file, tests/data/particles_list.dat.

AT3  Tests cover all mandatory functional and numerical requirements.

AT4  Tests reference the requirement identifiers they verify.

AT5  Cross-language comparison is required only when multiple implementations exist.

## Changelog

CL1  v0.1.0 — Initial specification.

CL2  v0.2.0 — Added I9 (command-line interface, named options); AT2 names the reference file location. Both arose from /speckit-specify questions.