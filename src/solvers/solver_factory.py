
from src.solvers.pysat_solver import PySATSolver


SUPPORTED_SOLVERS = ["g3", "g4", "m22"]


def create_solver(solver_name: str = "g3"):

    if solver_name not in SUPPORTED_SOLVERS:
        raise ValueError(
            f"Unsupported solver: {solver_name}. "
            f"Choose from: {SUPPORTED_SOLVERS}"
        )

    return PySATSolver(solver_name=solver_name)
