from pathlib import Path

from cumulus_library import cli, databases

ROOT = Path(__file__).parents[2]
SEED = ROOT / "tests/duckdb_data/seed.sql"


def run_study(study: str, database: Path):
    cli.main([
        "build",
        "--db-type", "duckdb",
        "--database", str(database),
        "--study-dir", str(ROOT / study),
        "--target", study,
    ])


def test_disease_study_builds_tables(tmp_path):
    database = tmp_path / "duck.db"
    backend = databases.DuckDatabaseBackend(str(database))
    backend.connect()
    with backend.connection as connection:
        connection.execute(SEED.read_text())

    # Run dependant studies
    run_study("genomics_facts", database)
    run_study("genomics_core", database)
    # Run disease study
    run_study("genomics_disease", database)

    expected_tables = {
        "genomics_disease__meta_date",
        "genomics_disease__meta_version",
        "genomics_disease__gene_disease",
        "genomics_disease__disease_summary",
        "genomics_disease__gene_summary",
        "genomics_disease__annotation_disease_summary",
        "genomics_disease__annotation_call_disease_summary",
    }
    backend.connect()
    with backend.connection as connection:
        tables = {
            row[0]
            for row in connection.execute(
                "SELECT table_name FROM information_schema.tables"
            ).fetchall()
        }
        disease_counts = connection.execute("""
            SELECT variant_count, sample_count
            FROM genomics_disease__disease_summary
            WHERE disease_id = 'type_2_diabetes'
        """).fetchone()
        gene_counts = connection.execute("""
            SELECT variant_count, sample_count
            FROM genomics_disease__gene_summary
            WHERE gene = 'TCF7L2'
        """).fetchone()
        disease_columns = {row[0] for row in connection.execute(
            "DESCRIBE genomics_disease__disease_summary"
        ).fetchall()}
        gene_columns = {row[0] for row in connection.execute(
            "DESCRIBE genomics_disease__gene_summary"
        ).fetchall()}

    assert expected_tables <= tables
    assert disease_counts == (2, 4)
    assert gene_counts == (2, 4)
    assert disease_columns == {"disease_id", "variant_count", "sample_count"}
    assert gene_columns == {"gene", "variant_count", "sample_count"}
