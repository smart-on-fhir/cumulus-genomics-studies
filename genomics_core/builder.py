from cumulus_library import BaseTableBuilder, StudyConfig, StudyManifest
from cumulus_library.template_sql import base_templates


class GenomicsCoreBuilder(BaseTableBuilder):
    display_text = "Building genomics core queries..."

    def prepare_queries(
        self,
        config: StudyConfig,
        manifest: StudyManifest,
        *args,
        **kwargs,
    ):
        query_path = manifest._study_path / "queries"
        query_files = sorted(
            file for file in query_path.iterdir()
            if file.name.endswith((".sql", ".sql.jinja"))
        )
        for query_file in query_files:
            if query_file.name.endswith(".sql.jinja"):
                template_name = query_file.name.removesuffix(".sql.jinja")
                sql = base_templates.get_template(template_name, path=query_path)
            else:
                sql = query_file.read_text(encoding="utf-8")
            if sql.strip():
                self.queries.append(sql)
