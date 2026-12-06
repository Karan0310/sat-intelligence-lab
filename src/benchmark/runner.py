
from src.solvers.solver_factory import create_solver


def run_benchmark(
    clauses: list[list[int]],
    solver_names: list[str] | None = None,
):
    if solver_names is None:
        solver_names = ["g3"]

    results = []

    for solver_name in solver_names:
        solver = create_solver(solver_name)
        result = solver.solve(clauses)
        results.append(result)

    return results
