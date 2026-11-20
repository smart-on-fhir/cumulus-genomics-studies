from pathlib import Path

from cumulus_library import cli, databases

ROOT = Path(__file__).parents[2]
SEED = ROOT / "tests/duckdb_data/seed.sql"
STUDY_DIR = ROOT / "genomics_core"


def test_genomics_core_builds_tables(tmp_path):
    database = tmp_path / "duck.db"
    backend = databases.DuckDatabaseBackend(str(database))
    backend.connect()
    with backend.connection as connection:
        connection.execute(SEED.read_text())

    cli.main([
        "build",
        "--db-type", "duckdb",
        "--database", str(database),
        "--study-dir", str(STUDY_DIR),
        "--target", "genomics_core",
    ])

    expected_tables = {
        "genomics_core__samples",
        "genomics_core__patients",
        "genomics_core__calls",
        "genomics_core__genotypes",
        "genomics_core__annotation_records",
        "genomics_core__gene_summary",
        "genomics_core__annotation_call_records",
        "genomics_core__annotation_summary",
        "genomics_core__annotation_call_summary",
    }
    backend.connect()
    with backend.connection as connection:
        tables = {
            row[0]
            for row in connection.execute(
                "SELECT table_name FROM information_schema.tables"
            ).fetchall()
        }

    assert expected_tables <= tables
