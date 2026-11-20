CREATE TABLE sample (
    identifier STRUCT(value VARCHAR)[],
    subject STRUCT(reference VARCHAR)
);
CREATE TABLE sample_variant (
    vrs_id VARCHAR,
    genotype VARCHAR,
    sample_ids INTEGER[],
    vcf_id VARCHAR
);
CREATE TABLE variant (
    chrom VARCHAR,
    start INTEGER,
    ref VARCHAR,
    alleles VARCHAR[],
    vrs_id VARCHAR,
    gene VARCHAR
);
CREATE TABLE annotation (
    vrs_id VARCHAR,
    key VARCHAR,
    val_arr_str VARCHAR[],
    val_arr_num FLOAT[]
);

INSERT INTO sample (identifier, subject) VALUES
    ([{'value': 'sample-a'}, {'value': '1'}], {'reference': 'Patient/a'}),
    ([{'value': 'sample-a'}, {'value': '2'}], {'reference': 'Patient/a'}),
    ([{'value': 'sample-b'}, {'value': '3'}], {'reference': 'Patient/b'}),
    ([{'value': 'sample-c'}, {'value': '4'}], {'reference': 'Patient/c'}),
    ([{'value': 'sample-d'}, {'value': '5'}], {'reference': 'Patient/d'}),
    ([{'value': 'bad-id'}, {'value': '6'}], {'reference': 'Patient/e'}),
    ([{'value': 'sample-f'}, {'value': '7'}], {'reference': 'Patient/f'}),
    ([{'value': 'sample-g'}, {'value': '8'}], {'reference': 'Patient/g'});

INSERT INTO sample_variant (vrs_id, genotype, sample_ids, vcf_id) VALUES
    ('v1', '0/1', [1, 2, 3, 7, 8], 'file1'),
    ('v1', '0/1', [1, 2, 3], 'file2'),
    ('v2', '1/1', [1], 'file1'),
    ('v3', '1', [3], 'file1'),
    ('v4', '0/2', [1], 'file1'),
    ('v5', '1/2', [3], 'file1'),
    ('v6', '0/1', [3], 'file1'),
    ('v7', '0/1', [3], 'file1'),
    ('unknown', './.', [4], 'file1'),
    ('partial', '1/.', [4], 'file1'),
    ('reference', '1/0', [4], 'file1'),
    ('outside', '0/1', [8], 'file1');

INSERT INTO variant (chrom, start, ref, alleles, vrs_id, gene) VALUES
    ('1', 100, 'A', ['T'], 'v1', 'TCF7L2'),
    ('1', 100, 'A', ['T'], 'v2', 'TCF7L2'),
    ('1', 100, 'A', ['T'], 'v3', 'IL33'),
    ('1', 100, 'A', ['T'], 'v4', ''),
    ('1', 100, 'A', ['T'], 'v5', 'IL33'),
    ('1', 100, 'A', ['T'], 'v6', 'IL33');

INSERT INTO annotation (vrs_id, key, val_arr_str, val_arr_num) VALUES
    ('v1', 'IHL_ANN__gene_symbol', ['TCF7L2', 'IL33'], NULL),
    ('v1', 'IHL_ANN__impact', ['LOW', 'HIGH'], NULL),
    ('v1', 'IHL_ANN__clinvar_significance', ['Benign', 'Likely_pathogenic'], NULL),
    ('v1', 'IHL_ANN__gnomad_af', ['0.001', '0.002'], NULL),
    ('v2', 'IHL_ANN__gene_symbol', ['TCF7L2'], NULL),
    ('v2', 'IHL_ANN__impact', ['HIGH'], NULL),
    ('v2', 'IHL_ANN__clinvar_significance', ['Pathogenic%2FLikely_pathogenic'], NULL),
    ('v2', 'IHL_ANN__gnomad_af', ['0.01'], NULL),
    ('v3', 'IHL_ANN__gene_symbol', ['IL33'], NULL),
    ('v3', 'IHL_ANN__impact', ['MODERATE'], NULL),
    ('v3', 'IHL_ANN__clinvar_significance', ['Conflicting_interpretations_of_pathogenicity'], NULL),
    ('v3', 'IHL_ANN__gnomad_af', ['.'], NULL),
    ('v4', 'IHL_ANN__gene_symbol', ['UNLISTED'], NULL),
    ('v4', 'IHL_ANN__impact', ['HIGH'], NULL),
    ('v4', 'IHL_ANN__clinvar_significance', ['Pathogenic'], NULL),
    ('v4', 'IHL_ANN__gnomad_af', ['0'], NULL),
    ('v5', 'IHL_ANN__gene_symbol', ['IL33', 'IL33'], NULL),
    ('v5', 'IHL_ANN__impact', ['LOW', 'LOW'], NULL),
    ('v5', 'IHL_ANN__gnomad_af', ['0.001', '0.1'], NULL),
    ('v6', 'IHL_ANN__gene_symbol', ['IL33'], NULL),
    ('v6', 'IHL_ANN__gnomad_af', ['-0.1'], NULL);

CREATE TABLE pyarrow_cache (
    table_name VARCHAR, file_array VARCHAR, schema VARCHAR
)