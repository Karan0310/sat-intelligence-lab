
from collections import Counter


def characterize_instance(instance) -> dict:
    """
    Extract structural features from a parsed SATInstance.

    This function is deterministic and does not modify the
    original SAT instance.
    """

    clauses = instance.clauses
    num_variables = instance.num_variables
    num_clauses = instance.num_clauses

    clause_lengths = Counter()
    variable_occurrences = Counter()

    positive_literals = 0
    negative_literals = 0
    unit_clauses = 0
    empty_clauses = 0
    horn_clauses = 0

    total_literals = 0

    for clause in clauses:
        clause_length = len(clause)

        clause_lengths[clause_length] += 1
        total_literals += clause_length

        if clause_length == 0:
            empty_clauses += 1

        if clause_length == 1:
            unit_clauses += 1

        positive_in_clause = 0

        for literal in clause:
            variable = abs(literal)
            variable_occurrences[variable] += 1

            if literal > 0:
                positive_literals += 1
                positive_in_clause += 1
            else:
                negative_literals += 1

        # Horn clause: at most one positive literal.
        if positive_in_clause <= 1:
            horn_clauses += 1

    used_variables = len(variable_occurrences)
    unused_variables = num_variables - used_variables

    average_clause_length = (
        total_literals / num_clauses if num_clauses else 0.0
    )

    clause_variable_ratio = (
        num_clauses / num_variables if num_variables else 0.0
    )

    average_variable_occurrence = (
        total_literals / used_variables if used_variables else 0.0
    )

    return {
        "num_variables": num_variables,
        "num_clauses": num_clauses,
        "total_literals": total_literals,

        "used_variables": used_variables,
        "unused_variables": unused_variables,

        "positive_literals": positive_literals,
        "negative_literals": negative_literals,

        "positive_literal_ratio": (
            positive_literals / total_literals
            if total_literals else 0.0
        ),

        "negative_literal_ratio": (
            negative_literals / total_literals
            if total_literals else 0.0
        ),

        "clause_length_distribution": dict(
            sorted(clause_lengths.items())
        ),

        "average_clause_length": average_clause_length,
        "minimum_clause_length": min(clause_lengths, default=0),
        "maximum_clause_length": max(clause_lengths, default=0),

        "clause_variable_ratio": clause_variable_ratio,

        "unit_clauses": unit_clauses,
        "empty_clauses": empty_clauses,

        "horn_clauses": horn_clauses,
        "horn_clause_ratio": (
            horn_clauses / num_clauses if num_clauses else 0.0
        ),

        "average_variable_occurrence": average_variable_occurrence,
        "maximum_variable_occurrence": max(
            variable_occurrences.values(), default=0
        ),

        "variable_occurrence_frequency": dict(
            sorted(variable_occurrences.items())
        ),
    }
