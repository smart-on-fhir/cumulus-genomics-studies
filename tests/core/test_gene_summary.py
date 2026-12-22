from pathlib import Path

from cumulus_library import databases


def test_gene_summary_query():
    backend = databases.DuckDatabaseBackend(":memory:")
    backend.connect()
    with backend.connection as connection:
        connection.execute(Path("tests/duckdb_data/seed.sql").read_text())
        connection.execute(Path("genomics_core/queries/01_samples.sql").read_text())
        connection.execute(Path("genomics_core/queries/03_calls.sql").read_text())
        connection.execute(Path("genomics_core/queries/05_gene_summary.sql").read_text())

        assert connection.execute("""
            SELECT gene, sample_count, variant_count
            FROM genomics_core__gene_summary
            ORDER BY gene
        """).fetchall() == [
            ("", 1, 1),
            ("IL33", 1, 3),
            ("TCF7L2", 4, 2),
        ]
