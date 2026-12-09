Architecture — how the data will flow

1. Python generates the five raw CSV datasets.



2. Python validates and cleans the datasets.



3. Cleaned telemetry is loaded into the duckdb and SQL environment for log investigation.



4. The same cleaned datasets are loaded into DuckDB for relational modelling and SQL analysis.


5. Creating a ETL pipeline for repeatable ingestion of data


6. Curated analytical outputs feed Power BI.



## Functional and non-functional requirements
These are the requirements we'll use to validate whether our project actually works.

Functional requirements
ID	Requirement
FR01	Generate five related telemetry datasets.
FR02	Clean and validate all generated datasets.
FR03	Calculate request success and failure metrics.
FR04	Identify slow APIs and dependencies.
FR05	Correlate exceptions, traces and requests.
FR06	Store analytical data in DuckDB.
FR07	Build a Power BI dashboard with operational KPIs.

Non-functional requirements
- NFR01: The project must run locally wherever possible.
- NFR02: All generated data must be synthetic.
- NFR03: Data quality checks must be reproducible.
- NFR04: Code and queries must be documented.
- NFR05: The project must not require paid cloud services.