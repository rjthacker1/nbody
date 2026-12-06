from __future__ import annotations

import argparse
import sys

from .energy import linear_momentum, relative_energy_error, total_energy
from .integration import integrate
from .particles import (
    read_particles,
    validate_parameters,
    validate_particle_state,
    write_particles,
)


class NBodyArgumentParser(argparse.ArgumentParser):
    def error(self, message: str) -> None:
        raise ValueError(message)


def build_parser() -> argparse.ArgumentParser:
    parser = NBodyArgumentParser(prog="nbody")
    parser.add_argument("input_file")
    parser.add_argument("output_file")
    parser.add_argument("--eps", type=float)
    parser.add_argument("--dt", type=float)
    parser.add_argument("--nsteps", type=int)
    return parser


def _validate_argv(argv: list[str]) -> None:
    option_names = ("--eps", "--dt", "--nsteps")
    counts = {name: 0 for name in option_names}
    for index, token in enumerate(argv):
        if token.startswith("--"):
            name = token.split("=", 1)[0]
            if name in counts:
                counts[name] += 1
                if "=" not in token and (
                    index + 1 >= len(argv) or argv[index + 1].startswith("--")
                ):
                    raise ValueError(f"missing value for {name}")
            elif "=" not in token:
                raise ValueError(f"unknown option '{token}'")
        if token == "--eps" or token == "--dt" or token == "--nsteps":
            continue

    repeated = [name for name, count in counts.items() if count > 1]
    if repeated:
        raise ValueError(f"option may appear only once: {repeated[0]}")


def main(argv: list[str] | None = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    try:
        _validate_argv(argv)
        parser = build_parser()
        args = parser.parse_args(argv)
        eps = 0.01 if args.eps is None else args.eps
        dt = 0.001 if args.dt is None else args.dt
        nsteps = 100 if args.nsteps is None else args.nsteps
        parameters = validate_parameters(eps, dt, nsteps)

        state = read_particles(args.input_file)
        state = validate_particle_state(state.positions, state.velocities, state.masses)
        initial_energy = total_energy(
            state.positions, state.velocities, state.masses, parameters.eps
        )
        initial_momentum = linear_momentum(state.velocities, state.masses)

        final_positions, final_velocities = integrate(
            state.positions,
            state.velocities,
            state.masses,
            eps=parameters.eps,
            dt=parameters.dt,
            nsteps=parameters.nsteps,
        )
        final_state = validate_particle_state(
            final_positions, final_velocities, state.masses
        )
        final_energy = total_energy(
            final_state.positions,
            final_state.velocities,
            final_state.masses,
            parameters.eps,
        )
        final_momentum = linear_momentum(final_state.velocities, final_state.masses)
        if not abs(float(initial_momentum[0]) - float(final_momentum[0])) >= 0:
            raise ValueError("momentum calculation failed")

        write_particles(args.output_file, final_state)
        relative_error = relative_energy_error(initial_energy, final_energy)
        print(f"Initial energy: {initial_energy:.17e}")
        print(f"Final energy: {final_energy:.17e}")
        if relative_error is None:
            print("Relative energy error: undefined")
        else:
            print(f"Relative energy error: {relative_error:.17e}")
        return 0
    except (ValueError, argparse.ArgumentError) as exc:
        print(f"nbody: error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
