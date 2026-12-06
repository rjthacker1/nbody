import numpy as np
import pytest

from nbody.particles import read_particles, validate_parameters


def test_validate_parameters_boundaries():
    parameters = validate_parameters(0.01, 0.001, 0)
    assert parameters.eps == 0.01
    assert parameters.dt == 0.001
    assert parameters.nsteps == 0


@pytest.mark.parametrize(
    ("eps", "dt", "nsteps"),
    [
        (0.009, 0.001, 1),
        (0.01, 0.0, 1),
        (0.01, 0.001, -1),
        (np.nan, 0.001, 1),
    ],
)
def test_reject_invalid_parameters(eps, dt, nsteps):
    with pytest.raises(ValueError):
        validate_parameters(eps, dt, nsteps)


def test_read_reference_fixture():
    state = read_particles("tests/data/particles_list.dat")
    assert state.count == 1000
    assert state.positions.shape == (1000, 3)
    assert state.velocities.shape == (1000, 3)
    assert np.allclose(state.masses, 0.001)


def test_reject_malformed_file(tmp_path):
    path = tmp_path / "bad.dat"
    path.write_text("1 2 3 4 5\n")
    with pytest.raises(ValueError):
        read_particles(path)
