
import time

from pysat.solvers import Solver

from src.solvers.base_solver import BaseSolver, SolverResult


class PySATSolver(BaseSolver):

    def __init__(self, solver_name: str = "g3"):
        self.solver_name = solver_name

    def solve(self, clauses: list[list[int]]) -> SolverResult:

        start_time = time.perf_counter()

        with Solver(name=self.solver_name, bootstrap_with=clauses) as solver:

            satisfiable = solver.solve()
            runtime = time.perf_counter() - start_time

            model = solver.get_model() if satisfiable else None

            try:
                statistics = solver.accum_stats()
            except (AttributeError, NotImplementedError):
                statistics = {}

        return SolverResult(
            status="SAT" if satisfiable else "UNSAT",
            satisfiable=satisfiable,
            runtime_seconds=runtime,
            solver_name=self.solver_name,
            model=model,
            statistics=statistics,
        )
