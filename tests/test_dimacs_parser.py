import pytest

from src.ingestion.dimacs_parser import parse_dimacs


def create_cnf(tmp_path, content):
    path = tmp_path / "test.cnf"
    path.write_text(content, encoding="utf-8")
    return path


def test_valid_dimacs_file(tmp_path):
    path = create_cnf(
        tmp_path,
        "p cnf 3 2\n1 -2 0\n2 3 0\n"
    )

    result = parse_dimacs(path)

    assert result.num_variables == 3
    assert result.num_clauses == 2
    assert result.clauses == ((1, -2), (2, 3))
    assert len(result.sha256) == 64


def test_multiline_clause(tmp_path):
    path = create_cnf(
        tmp_path,
        "p cnf 3 1\n1 -2\n3 0\n"
    )

    result = parse_dimacs(path)

    assert result.clauses == ((1, -2, 3),)


def test_empty_clause(tmp_path):
    path = create_cnf(tmp_path, "p cnf 2 1\n0\n")

    result = parse_dimacs(path)

    assert result.clauses == ((),)


def test_comments_are_ignored(tmp_path):
    path = create_cnf(
        tmp_path,
        "c Test problem\np cnf 2 1\nc Another comment\n1 -2 0\n"
    )

    result = parse_dimacs(path)

    assert result.clauses == ((1, -2),)


def test_missing_header(tmp_path):
    path = create_cnf(tmp_path, "1 -2 0\n")

    with pytest.raises(ValueError, match="header"):
        parse_dimacs(path)


def test_invalid_literal(tmp_path):
    path = create_cnf(tmp_path, "p cnf 2 1\nabc 0\n")

    with pytest.raises(ValueError, match="Invalid literal"):
        parse_dimacs(path)


def test_out_of_range_variable(tmp_path):
    path = create_cnf(tmp_path, "p cnf 2 1\n3 0\n")

    with pytest.raises(ValueError, match="exceeds"):
        parse_dimacs(path)


def test_incorrect_clause_count(tmp_path):
    path = create_cnf(tmp_path, "p cnf 3 2\n1 2 0\n")

    with pytest.raises(ValueError, match="Declared"):
        parse_dimacs(path)


def test_missing_terminating_zero(tmp_path):
    path = create_cnf(tmp_path, "p cnf 2 1\n1 -2\n")

    with pytest.raises(ValueError, match="terminating zero"):
        parse_dimacs(path)


def test_missing_file():
    with pytest.raises(FileNotFoundError):
        parse_dimacs("data/instances/nonexistent.cnf")


def test_negative_header_count(tmp_path):
    path = create_cnf(tmp_path, "p cnf -2 1\n")

    with pytest.raises(ValueError, match="negative"):
        parse_dimacs(path)
