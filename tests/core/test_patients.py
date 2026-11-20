from pathlib import Path

from cumulus_library import databases


def test_patients_query():
    backend = databases.DuckDatabaseBackend(":memory:")
    backend.connect()
    with backend.connection as connection:
        connection.execute(Path("tests/duckdb_data/seed.sql").read_text())
        connection.execute(Path("genomics_core/queries/01_samples.sql").read_text())
        connection.execute(Path("genomics_core/queries/02_patients.sql").read_text())

        assert connection.execute("""
            SELECT subject_ref, sample_count, has_missing_sample_index
            FROM genomics_core__patients
            ORDER BY subject_ref
        """).fetchall() == [
            ("Patient/a", 2, 0),
            ("Patient/b", 1, 0),
            ("Patient/c", 1, 0),
            ("Patient/d", 1, 0),
            ("Patient/e", 1, 0),
            ("Patient/f", 1, 0),
            ("Patient/g", 1, 0),
        ]
