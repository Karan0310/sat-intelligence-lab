
from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Optional


@dataclass
class SolverResult:
    status: str
    satisfiable: Optional[bool]
    runtime_seconds: float
    solver_name: str
    model: Optional[list[int]] = None
    statistics: Optional[dict] = None


class BaseSolver(ABC):

    @abstractmethod
    def solve(self, clauses: list[list[int]]) -> SolverResult:
        """Solve a CNF formula and return its result."""
        raise NotImplementedError
