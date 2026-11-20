from cumulus_library import BaseTableBuilder, StudyConfig, StudyManifest
from cumulus_library.template_sql import base_templates


class GenomicsDiseaseBuilder(BaseTableBuilder):
    display_text = "Building genomics disease queries..."

    def prepare_queries(
        self,
        config: StudyConfig,
        manifest: StudyManifest,
        *args,
        **kwargs,
    ):
        template_path = manifest._study_path / "queries"
        for template_file in sorted(template_path.glob("*.sql.jinja")):
            template_name = template_file.name.removesuffix(".sql.jinja")
            sql = base_templates.get_template(template_name, path=template_path)
            if sql.strip():
                self.queries.append(sql)