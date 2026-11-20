CREATE TABLE genomics_core__annotation_records AS
WITH filtered_annotations AS (
    SELECT a.vrs_id, a.key, a.val_arr_str, a.val_arr_num
    FROM annotation AS a
    WHERE a.key IN (
        'IHL_ANN__impact', 'IHL_ANN__clinvar_significance', 'IHL_ANN__gnomad_af'
    )
    AND EXISTS (
        SELECT 1 FROM genomics_core__calls AS c
        WHERE c.vrs_id = a.vrs_id
    )
), annotation_values AS (
    SELECT a.vrs_id, a.key, u.annotation_index, u.annotation_value
    FROM filtered_annotations AS a
    CROSS JOIN UNNEST(a.val_arr_str)
        WITH ORDINALITY AS u(annotation_value, annotation_index)

    UNION ALL

    SELECT a.vrs_id, a.key, u.annotation_index,
        CAST(u.annotation_value AS VARCHAR) AS annotation_value
    FROM filtered_annotations AS a
    CROSS JOIN UNNEST(a.val_arr_num)
        WITH ORDINALITY AS u(annotation_value, annotation_index)
    WHERE a.val_arr_str IS NULL OR a.val_arr_str = ARRAY[]
), pivoted AS (
    SELECT
        annotation_values.vrs_id,
        v.gene,
        max(CASE WHEN key = 'IHL_ANN__impact' THEN annotation_value END) AS impact,
        max(CASE WHEN key = 'IHL_ANN__clinvar_significance' THEN annotation_value END)
            AS clinvar_significance,
        max(CASE WHEN key = 'IHL_ANN__gnomad_af' THEN annotation_value END) AS gnomad_af_text
    FROM annotation_values
        JOIN variant AS v ON v.vrs_id = annotation_values.vrs_id
    GROUP BY annotation_values.vrs_id, v.gene, annotation_index
)
SELECT vrs_id, gene, impact, clinvar_significance,
    try_cast(nullif(trim(gnomad_af_text), '.') AS double) AS gnomad_af,
    CASE
        WHEN try_cast(nullif(trim(gnomad_af_text), '.') AS double) IS NULL THEN 'NOT IN GNOMAD'
        WHEN try_cast(nullif(trim(gnomad_af_text), '.') AS double) < 0.01 THEN 'RARE'
        WHEN try_cast(nullif(trim(gnomad_af_text), '.') AS double) < 0.5 THEN 'LOW FREQUENCY'
        ELSE 'COMMON'
    END AS gnomad_af_text
FROM pivoted;