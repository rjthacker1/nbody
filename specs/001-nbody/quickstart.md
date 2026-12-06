# Quickstart Validation

## Prerequisites

- Python 3.11 or newer
- NumPy
- pytest

Install project and test dependencies from the repository root:

```bash
python -m pip install -e .
python -m pip install pytest
```

## Run the reference simulation

```bash
python -m nbody tests/data/particles_list.dat /tmp/nbody-output.dat
```

This uses `eps = 0.01`, `dt = 0.001`, and `nsteps = 100`. The output contains one
`x y z vx vy vz` row per input particle and is written with 17-digit scientific precision.

Override parameters explicitly:

```bash
python -m nbody tests/data/particles_list.dat /tmp/nbody-output.dat \
  --eps 0.01 --dt 0.001 --nsteps 10
```

Options may appear in any order but each option may occur only once.

## Validate the implementation

```bash
pytest
```

The pytest suite will cover:

- reading the reference fixture and rejecting malformed or non-finite input;
- zero acceleration for one particle;
- finite forces at zero separation;
- equal and opposite pairwise forces;
- unchanged state for `nsteps = 0`;
- constant velocity for `N = 1`;
- momentum conservation for the reference fixture;
- reference relative energy error below `1e-3`;
- two-body softened circular-orbit convergence near second order;
- CLI success, invalid options, and nonzero error status;
- 17-digit output precision and identical particle order.

Success criteria are the acceptance properties in [the specification](./spec.md),
including independent agreement within `1e-10` if another implementation is present.
