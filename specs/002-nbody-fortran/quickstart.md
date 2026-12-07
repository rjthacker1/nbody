# Quickstart Validation

## Prerequisites

- GNU Fortran 13 or another gfortran supporting Fortran 2008
- GNU Make
- Python 3.11+
- NumPy and pytest for cross-language verification

Verify the compiler:

```bash
gfortran --version
```

## Build

```bash
make -C fortran
```

The build creates `fortran/nbody`.

## Run independently

```bash
./fortran/nbody tests/data/particles_list.dat /tmp/nbody-fortran.dat
```

Override parameters:

```bash
./fortran/nbody tests/data/particles_list.dat /tmp/nbody-fortran.dat \
  --eps 0.01 --dt 0.001 --nsteps 10
```

## Verify the Fortran implementation

```bash
pytest tests/integration/test_fortran_cli.py
make -C fortran test
```

The validation should confirm:

- 1000 output rows and six finite values per row;
- 17-significant-digit output precision;
- reference momentum difference <= `1e-12`;
- reference relative energy error <= `1e-3`;
- N=1, nsteps=0, force symmetry, zero separation, and same-time force behavior;
- softened two-body convergence ratio between `3.5` and `4.5`;
- every final position and velocity component agrees with Python within `1e-10`;
- invalid options and malformed files return nonzero statuses.
