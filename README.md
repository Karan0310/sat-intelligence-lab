# SAT Intelligence Lab

**A structured benchmarking and characterization environment for Boolean Satisfiability (SAT) problems.**

SAT Intelligence Lab is a Python-based research project designed to analyze SAT instances, extract structural characteristics, execute multiple SAT solvers, and persist experimental results for comparison and further analysis.

The project establishes a reproducible workflow connecting SAT instance ingestion, structural analysis, solver execution, and benchmark data storage.

## Overview

The Boolean Satisfiability Problem (SAT) is a fundamental problem in computer science and computational complexity.

Different SAT instances can exhibit substantially different structural properties, which may influence how solvers perform.

SAT Intelligence Lab provides an environment for studying these properties and collecting solver performance data in a structured manner.

## Key Capabilities

- **DIMACS Parsing:** Reads and parses SAT instances in standard DIMACS CNF format.
- **Instance Ingestion:** Registers SAT instances and uses SHA-256 hashing to identify duplicate instances.
- **Structural Characterization:** Extracts features such as variable counts, clause distributions, literal polarity, Horn clauses, and variable occurrence frequencies.
- **Multi-Solver Benchmarking:** Integrates multiple SAT solvers through the PySAT ecosystem.
- **Performance Tracking:** Collects solver execution times, statuses, and available solver statistics.
- **Persistent Storage:** Uses DuckDB to store SAT instances, extracted features, solver runs, and performance metrics.

## Architecture

The project follows a modular pipeline:

```text
        DIMACS CNF Files
               |
               v
        DIMACS Parser
               |
               v
       Instance Ingestion
               |
               v
    Structural Characterization
               |
               v
         DuckDB Storage
               |
               v
        SAT Solver Engine
               |
               v
       Benchmark Execution
               |
               v
     Results & Metrics Storage
```

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core implementation |
| PySAT | SAT solver integration |
| DuckDB | Experimental data persistence |
| DIMACS CNF | SAT instance representation |
| SHA-256 | Instance deduplication |
| Git & GitHub | Version control |

## Project Structure

```text
sat-intelligence-lab/
│
├── data/
│   ├── instances/
│   └── sat_lab.duckdb
│
├── src/
│   ├── benchmark/
│   │   ├── cli.py
│   │   └── persistence.py
│   │
│   ├── database/
│   │   ├── connection.py
│   │   └── init_db.py
│   │
│   ├── ingestion/
│   │   ├── dimacs_parser.py
│   │   └── ingest.py
│   │
│   └── characterization.py
│
└── README.md
```

*Note: The structure above highlights the main project components.*

## Running a Benchmark

After installing the project dependencies and initializing the database, execute a benchmark using:

```powershell
python -m src.benchmark.cli --file data/instances/sample.cnf --solvers g3 g4 m22
```

The command executes the selected SAT solvers against the specified DIMACS instance.

Solver results and associated metrics are persisted for subsequent analysis.

## Database

DuckDB provides persistent storage for experimental data.

The database includes the following core tables:

| Table | Description |
|---|---|
| `sat_instances` | Registered SAT instances and metadata |
| `solver_runs` | Individual solver execution records |
| `solver_metrics` | Runtime and available solver statistics |
| `instance_features` | Extracted structural characteristics |

## Research Direction

The central motivation behind SAT Intelligence Lab is to create a structured foundation for investigating relationships between SAT instance characteristics and solver performance.

Potential research directions include:

- Studying how clause distributions relate to solver runtime.
- Investigating the influence of variable occurrence patterns.
- Comparing solver performance across structurally different instances.
- Identifying structural properties associated with solver difficulty.
- Exploring whether instance characteristics can help inform solver selection.

These are potential future research directions, not claims of results established by the current implementation.

## Limitations

This release establishes the foundational ingestion, characterization, benchmarking, and persistence pipeline.

It does not claim to provide a trained solver-selection model, a universally optimal solver recommendation system, or a proven prediction of SAT instance difficulty.

## Release

**Version:** v1.0.0

**Status:** Initial completed release

**Repository:** https://github.com/Karan0310/sat-intelligence-lab

## Author

**Karan Saxena**

GitHub: [@Karan0310](https://github.com/Karan0310)

---

*SAT Intelligence Lab — Exploring the relationship between SAT instance structure and solver performance.*
