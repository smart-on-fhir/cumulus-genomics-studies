from pathlib import Path

from cumulus_library import databases


def test_samples_query():
    backend = databases.DuckDatabaseBackend(":memory:")
    backend.connect()
    with backend.connection as connection:
        connection.execute(Path("tests/duckdb_data/seed.sql").read_text())
        connection.execute(Path("genomics_core/queries/01_samples.sql").read_text())

        assert connection.execute("""
            SELECT sample_index, sample_id, subject_ref
            FROM genomics_core__samples
            ORDER BY sample_index
        """).fetchall() == [
            (1, "sample-a", "Patient/a"),
            (2, "sample-a", "Patient/a"),
            (3, "sample-b", "Patient/b"),
            (4, "sample-c", "Patient/c"),
            (5, "sample-d", "Patient/d"),
            (6, "bad-id", "Patient/e"),
            (7, "sample-f", "Patient/f"),
            (8, "sample-g", "Patient/g"),
        ]
