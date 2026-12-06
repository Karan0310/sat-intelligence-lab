
from src.solvers.solver_factory import create_solver


def run_benchmark(
    clauses: list[list[int]],
    solver_names: list[str] | None = None,
) -> list[dict]:

    if solver_names is None:
        solver_names = ["g3"]

    results = []

    for solver_name in solver_names:
        solver = create_solver(solver_name)
        result = solver.solve(clauses)

        results.append({
            "solver_name": result.solver_name,
            "status": result.status,
            "satisfiable": result.satisfiable,
            "runtime_seconds": result.runtime_seconds,
            "model": result.model,
            "statistics": result.statistics,
        })

    return results
