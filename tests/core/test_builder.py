import importlib.util
from pathlib import Path
from types import SimpleNamespace


def test_builder_loads_sql_and_renders_templates_in_order(tmp_path):
    builder_path = Path(__file__).parents[2] / "genomics_core/builder.py"
    spec = importlib.util.spec_from_file_location("genomics_core_builder", builder_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    query_dir = tmp_path / "queries"
    query_dir.mkdir()
    (query_dir / "01_first.sql").write_text("SELECT '{{ untouched }}'", encoding="utf-8")
    (query_dir / "02_second.sql.jinja").write_text("SELECT {{ 2 + 3 }}", encoding="utf-8")
    (query_dir / "03_empty.sql").write_text("  \n", encoding="utf-8")
    (query_dir / "ignored.txt").write_text("ignored", encoding="utf-8")

    builder = module.GenomicsCoreBuilder()
    builder.prepare_queries(config=None, manifest=SimpleNamespace(_study_path=tmp_path))

    assert builder.queries == ["SELECT '{{ untouched }}'", "SELECT 5"]
