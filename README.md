# nbody
A final attempt at creating a repository for a spec-based nbody code development to show students how the process works.

## Python implementation

Run the reference 1000-particle simulation:

```bash
python -m nbody tests/data/particles_list.dat /tmp/nbody-output.dat
```

The defaults are `eps=0.01`, `dt=0.001`, and `nsteps=100`. Options may be supplied
in any order:

```bash
python -m nbody INPUT OUTPUT --eps 0.01 --dt 0.001 --nsteps 100
```

Run tests with:

```bash
python -m pip install -e ".[test]"
pytest
```
