
CREATE TABLE IF NOT EXISTS instance_features (
    instance_id VARCHAR PRIMARY KEY,
    
    total_literals INTEGER,
    used_variables INTEGER,
    unused_variables INTEGER,

    positive_literals INTEGER,
    negative_literals INTEGER,
    positive_literal_ratio DOUBLE,
    negative_literal_ratio DOUBLE,

    average_clause_length DOUBLE,
    minimum_clause_length INTEGER,
    maximum_clause_length INTEGER,

    clause_variable_ratio DOUBLE,

    unit_clauses INTEGER,
    empty_clauses INTEGER,

    horn_clauses INTEGER,
    horn_clause_ratio DOUBLE,

    average_variable_occurrence DOUBLE,
    maximum_variable_occurrence INTEGER,

    clause_length_distribution VARCHAR,
    variable_occurrence_frequency VARCHAR,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (instance_id)
        REFERENCES sat_instances(instance_id)
);
