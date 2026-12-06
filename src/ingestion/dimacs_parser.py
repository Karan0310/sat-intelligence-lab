from dataclasses import dataclass
from pathlib import Path
import hashlib


@dataclass(frozen=True)
class SATInstance:
    num_variables: int
    num_clauses: int
    clauses: tuple
    sha256: str
    file_path: str


def parse_dimacs(file_path):
    """
    Parse and validate a DIMACS CNF file.

    Returns a SATInstance containing the parsed clauses
    and SHA-256 fingerprint of the original file.
    """
    path = Path(file_path)

    if not path.is_file():
        raise FileNotFoundError(f"SAT instance not found: {path}")

    raw_content = path.read_bytes()

    try:
        content = raw_content.decode("utf-8-sig")
    except UnicodeDecodeError as exc:
        raise ValueError("DIMACS file must use UTF-8 encoding") from exc

    sha256 = hashlib.sha256(raw_content).hexdigest()

    num_variables = None
    declared_clauses = None
    clauses = []
    current_clause = []

    for line_number, line in enumerate(content.splitlines(), start=1):
        stripped = line.strip()

        if not stripped or stripped.startswith("c"):
            continue

        if stripped.startswith("p"):
            if num_variables is not None:
                raise ValueError("Multiple DIMACS headers found")

            parts = stripped.split()

            if len(parts) != 4 or parts[0] != "p" or parts[1] != "cnf":
                raise ValueError(
                    f"Invalid DIMACS header on line {line_number}"
                )

            try:
                num_variables = int(parts[2])
                declared_clauses = int(parts[3])
            except ValueError as exc:
                raise ValueError("Header counts must be integers") from exc

            if num_variables < 0 or declared_clauses < 0:
                raise ValueError("Header counts cannot be negative")

            continue

        if num_variables is None:
            raise ValueError("DIMACS header must appear before clauses")

        for token in stripped.split():
            try:
                literal = int(token)
            except ValueError as exc:
                raise ValueError(
                    f"Invalid literal on line {line_number}: {token}"
                ) from exc

            if literal == 0:
                clauses.append(tuple(current_clause))
                current_clause = []
            else:
                if abs(literal) > num_variables:
                    raise ValueError(
                        f"Literal {literal} exceeds declared variable count "
                        f"on line {line_number}"
                    )

                current_clause.append(literal)

    if num_variables is None:
        raise ValueError("Missing DIMACS problem header")

    if current_clause:
        raise ValueError("Last clause is missing its terminating zero")

    if len(clauses) != declared_clauses:
        raise ValueError(
            f"Declared {declared_clauses} clauses, "
            f"but found {len(clauses)}"
        )

    return SATInstance(
        num_variables=num_variables,
        num_clauses=len(clauses),
        clauses=tuple(clauses),
        sha256=sha256,
        file_path=str(path.resolve())
    )
