# Genomics Studies

This repo has three studies in it:

- `genomics_facts`: static tables of various genomic knowledge bases
- `genomics_core`: summary statistics of all cumulus genomic data stored in the target DB
- `genomics_disease`: genomic facts about disease applied to the core table

The core and facts tables have no dependencies. The disease table depends on both core and facts.

## Building Studies

These instructions assume you have a database already loaded with genomic data via the 
[Cumulus Genomics ETL](https://github.com/smart-on-fhir/cumulus-genomics-etl/). They also
expect you to have [Cumulus Library](https://github.com/smart-on-fhir/cumulus-library) installed.

Step 1: Set environment variables:

```shell
export CUMULUS_DB='cumulus_my_database_db'
```

Step 2: Install the studies in Cumulus Library:

```shell
# within your cumulus library env:
uv pip install git+https://github.com/smart-on-fhir/cumulus-genomics-studies.git
cumulus-library version
```

Step 3: Build the studies

```shell
cumulus-library build --database $CUMULUS_DB --target genomics_facts
cumulus-library build --database $CUMULUS_DB --target genomics_core
cumulus-library build --database $CUMULUS_DB --target genomics_disease
```
