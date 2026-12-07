# GNU Fortran Command-Line Contract

## Invocation

```text
./fortran/nbody INPUT_FILE OUTPUT_FILE [--eps EPS] [--dt DT] [--nsteps NSTEPS]
```

The executable must accept options in any order after the two required paths.

## Arguments

| Argument | Required | Default | Validation |
|---|---:|---:|---|
| `INPUT_FILE` | Yes | None | Existing readable six-column whitespace file |
| `OUTPUT_FILE` | Yes | None | Valid writable output path |
| `--eps EPS` | No | `0.01` | Finite 64-bit real, at least `0.01` |
| `--dt DT` | No | `0.001` | Finite 64-bit real greater than `0` |
| `--nsteps NSTEPS` | No | `100` | Integer greater than or equal to `0` |

Each option may occur at most once. Unknown options, repeated options, missing values,
malformed numeric values, malformed input, inaccessible files, and non-finite values
produce stderr diagnostics and a nonzero exit status.

## Input and Output

Input and output contain one particle per line:

```text
x y z vx vy vz
```

Particle count is the number of input records. Output order remains identical to input.
Every output value retains at least 17 significant decimal digits of precision.

## Success Report

Print:

- initial total energy;
- final total energy;
- relative energy error, or `undefined` if initial energy is exactly zero.

## Exit Status

- `0`: valid parameters and state, finite results, and successful output write;
- nonzero: invalid parameters or files, malformed records, or non-finite results.
