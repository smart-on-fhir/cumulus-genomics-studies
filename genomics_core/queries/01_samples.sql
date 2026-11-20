CREATE TABLE genomics_core__samples AS
WITH normalized_samples AS (
    SELECT
        cast(trim(sample.identifier[2].value) AS integer) AS sample_index,
        trim(sample.identifier[1].value) AS sample_id,
        sample.subject.reference AS subject_ref
    FROM sample
    WHERE
        sample.subject.reference IS NOT NULL
        AND trim(sample.subject.reference) <> ''
        AND cardinality(sample.identifier) > 1
)
SELECT DISTINCT sample_index, sample_id, subject_ref
FROM normalized_samples
