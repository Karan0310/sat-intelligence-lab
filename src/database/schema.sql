CREATE TABLE IF NOT EXISTS sat_instances (
    instance_id VARCHAR PRIMARY KEY,
    instance_name VARCHAR NOT NULL,
    source VARCHAR,
    file_path VARCHAR,
    num_variables INTEGER,
    num_clauses INTEGER,
    known_status VARCHAR,
    sha256 VARCHAR,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS solver_runs (
    run_id VARCHAR PRIMARY KEY,
    instance_id VARCHAR NOT NULL,
    solver_name VARCHAR NOT NULL,
    solver_version VARCHAR,
    status VARCHAR,
    runtime_ms DOUBLE,
    exit_code INTEGER,
    started_at TIMESTAMP,
    completed_at TIMESTAMP,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS solver_metrics (
    metric_id VARCHAR PRIMARY KEY,
    run_id VARCHAR NOT NULL,
    metric_name VARCHAR NOT NULL,
    metric_value DOUBLE,
    metric_unit VARCHAR,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
