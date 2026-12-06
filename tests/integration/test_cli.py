import subprocess
import sys

import numpy as np


def run_nbody(tmp_path, *args):
    output = tmp_path / "output.dat"
    command = [
        sys.executable,
        "-m",
        "nbody",
        "tests/data/particles_list.dat",
        str(output),
        *map(str, args),
    ]
    result = subprocess.run(command, text=True, capture_output=True)
    return result, output


def test_cli_success_and_output(tmp_path):
    result, output = run_nbody(tmp_path, "--eps", "0.01", "--dt", "0.001", "--nsteps", "1")
    assert result.returncode == 0, result.stderr
    assert "Initial energy:" in result.stdout
    assert "Final energy:" in result.stdout
    data = np.loadtxt(output, ndmin=2)
    assert data.shape == (1000, 6)
    text = output.read_text()
    assert len(text.splitlines()) == 1000
    assert all(len(token.partition("e")[2]) >= 2 for line in text.splitlines() for token in line.split())


def test_repeated_option_is_rejected(tmp_path):
    result, _ = run_nbody(tmp_path, "--dt", "0.001", "--dt", "0.002")
    assert result.returncode != 0
    assert "only once" in result.stderr
