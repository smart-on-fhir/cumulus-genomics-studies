from pathlib import Path

from cumulus_library import databases


def test_calls_query():
    backend = databases.DuckDatabaseBackend(":memory:")
    backend.connect()
    with backend.connection as connection:
        connection.execute(Path("tests/duckdb_data/seed.sql").read_text())
        connection.execute(Path("genomics_core/queries/01_samples.sql").read_text())
        connection.execute(Path("genomics_core/queries/03_calls.sql").read_text())

        assert connection.execute("""
            SELECT gene, vrs_id, sample_id, genotype
            FROM genomics_core__calls
            ORDER BY gene, vrs_id, sample_id
        """).fetchall() == [
            ("", "v4", "sample-a", "0/2"),
            ("IL33", "v3", "sample-b", "1"),
            ("IL33", "v5", "sample-b", "1/2"),
            ("IL33", "v6", "sample-b", "0/1"),
            ("TCF7L2", "v1", "sample-a", "0/1"),
            ("TCF7L2", "v1", "sample-a", "0/1"),
            ("TCF7L2", "v1", "sample-a", "0/1"),
            ("TCF7L2", "v1", "sample-a", "0/1"),
            ("TCF7L2", "v1", "sample-b", "0/1"),
            ("TCF7L2", "v1", "sample-b", "0/1"),
            ("TCF7L2", "v1", "sample-f", "0/1"),
            ("TCF7L2", "v1", "sample-g", "0/1"),
            ("TCF7L2", "v2", "sample-a", "1/1"),
        ]
