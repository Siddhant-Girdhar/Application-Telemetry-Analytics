Project: Application Telemetry Analytics Platform

Business domain: Application Operations / Site Reliability / IT Analytics

Problem statement

Application operations teams receive large volumes of logs and telemetry from multiple services. Without a consolidated analytical view, identifying recurring failures, slow APIs and dependency bottlenecks takes time.

Proposed solution

Build a data pipeline that generates, processes and analyses synthetic application telemetry. Use KQL to investigate logs, DuckDB and SQL to model and analyse the data, and Power BI to communicate operational performance.


Primary stakeholders
- Application Support Team
- Operations Manager
- Engineering Team
- Business Stakeholders


Business objectives
1. Monitor application request volume and success rates.
2. Identify APIs with high response times.
3. Detect services generating repeated exceptions.
4. Investigate slow or failing database/API dependencies.
5. Provide a consolidated operational dashboard.
6. Support evidence-based recommendations to improve reliability.
Project boundaries

Included: synthetic data generation, ingestion, cleaning, validation, log analysis, analytical modelling, reporting and documentation.

Excluded: real customer data, Microsoft internal telemetry, production deployment, live alerting and paid cloud infrastructure.



Defining KPI's:

These are the metrics our platform will calculate.

KPI	Definition	Why it matters

Total Requests	Count of all requests	Measures application traffic
Failed Requests	Requests with unsuccessful status	Measures failures
Failure Rate	Failed requests / total requests × 100	Measures reliability
Average Response Time	Mean request duration in ms	Measures typical performance
P95 Response Time	95th percentile of request duration	Reveals slower user experiences
Exception Count	Number of recorded exceptions	Identifies application errors
Dependency Failure Rate	Failed dependency calls / total dependency calls × 100	Measures dependency reliability
Affected Users	Distinct users with failed requests	Measures user impact



## Success Criteria

1. Generate five related synthetic datasets.
2. Validate data quality and referential integrity.
3. Identify request failures and API performance issues.
4. Investigate exceptions and dependency failures using KQL.
5. Build a relational analytical model using DuckDB.
6. Develop a two-page Power BI dashboard.
7. Produce at least three evidence-backed operational findings.

## Key Business Questions

1. Which application service has the highest failure rate?
2. Which APIs have the highest P95 response time?
3. Which dependencies contribute most to latency?
4. Which exceptions occur most frequently?
5. How many users are affected by application failures?