# Command-Line Contract

## Invocation

```text
nbody INPUT_FILE OUTPUT_FILE [--eps EPS] [--dt DT] [--nsteps NSTEPS]
```

The Python module entry point is equivalently:

```text
python -m nbody INPUT_FILE OUTPUT_FILE [--eps EPS] [--dt DT] [--nsteps NSTEPS]
```

## Arguments

| Argument | Required | Default | Validation |
|---|---:|---:|---|
| `INPUT_FILE` | Yes | None | Existing readable whitespace-delimited six-column file |
| `OUTPUT_FILE` | Yes | None | Valid writable output path |
| `--eps EPS` | No | `0.01` | Finite float64, at least `0.01` |
| `--dt DT` | No | `0.001` | Finite float64 greater than `0` |
| `--nsteps NSTEPS` | No | `100` | Integer greater than or equal to `0` |

## Input Rows

Each row is exactly:

```text
x y z vx vy vz
```

Rows may contain whitespace separators. Every value must parse as float64 and be
finite. Blank lines are invalid rather than silently ignored. The number of rows is `N`.

## Output

The output has exactly the same number of rows and row order as the input. Every row is
written as six float64 values using scientific notation with at least 17 significant digits.

## Success Report

On success, the program reports initial energy, final energy, and relative energy error.
If initial energy is exactly zero, the relative energy error is reported as undefined.

## Exit Status

- `0`: valid parameters, finite simulation, and successful output write;
- nonzero: missing or repeated options, unknown options, malformed or inaccessible files,
  invalid constraints, or non-finite input or result.

The program MUST never fail silently. It MUST not write a partial or misleading final state
after a numerical or file failure.
