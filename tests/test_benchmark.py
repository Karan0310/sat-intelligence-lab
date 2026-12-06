
from src.benchmark.runner import run_benchmark


def test_single_solver_benchmark():

    clauses = [
        [1, 2],
        [-1],
        [-2, 3],
    ]

    results = run_benchmark(clauses, ["g3"])

    assert len(results) == 1
    assert results[0]["solver_name"] == "g3"
    assert results[0]["status"] == "SAT"
    assert results[0]["runtime_seconds"] >= 0


def test_multiple_solver_results():

    clauses = [
        [1, 2],
        [-1],
    ]

    results = run_benchmark(clauses, ["g3", "m22"])

    assert len(results) == 2
    assert all(r["status"] == "SAT" for r in results)
