
from src.solvers.solver_factory import create_solver


def test_satisfiable_formula():

    clauses = [
        [1, 2],
        [-1],
    ]

    solver = create_solver("g3")
    result = solver.solve(clauses)

    assert result.status == "SAT"
    assert result.satisfiable is True
    assert result.model is not None


def test_unsatisfiable_formula():

    clauses = [
        [1],
        [-1],
    ]

    solver = create_solver("g3")
    result = solver.solve(clauses)

    assert result.status == "UNSAT"
    assert result.satisfiable is False


def test_solver_runtime():

    clauses = [[1, 2], [-1]]

    result = create_solver().solve(clauses)

    assert result.runtime_seconds >= 0
    assert result.solver_name == "g3"

import pytest


def test_invalid_solver():
    from src.solvers.solver_factory import create_solver

    with pytest.raises(ValueError):
        create_solver("invalid_solver")


def test_empty_formula():
    from src.solvers.solver_factory import create_solver

    result = create_solver().solve([])

    assert result.status == "SAT"
    assert result.satisfiable is True