# Application Telemetry Analytics
### End-to-End Data Engineering and Business Intelligence Project

## Project Overview

This project demonstrates an end-to-end application telemetry analytics workflow using Python, Pandas, DuckDB, SQL, and Power BI.

The objective is to simulate an application monitoring environment, process telemetry data through a repeatable ETL pipeline, analyse application performance, identify potential bottlenecks, and present actionable findings through an interactive Power BI dashboard.

**This is an independent portfolio proof of concept using synthetic data. It does not contain Microsoft production telemetry or customer information.**

## Business Problem

Modern applications generate large volumes of telemetry data, including requests, exceptions, traces, and dependency calls.

The project explores how an analytics workflow can help answer questions such as:

- Which application services experience the highest failure rates?
- Which APIs have the slowest response times?
- When do unusual latency patterns occur?
- Which dependencies have higher latency or failure rates?
- What areas should engineering teams investigate first?

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data generation and ETL orchestration |
| Pandas | Data cleaning and transformation |
| DuckDB | Analytical database |
| SQL | Data analysis and aggregations |
| Power BI | Interactive dashboards and reporting |
| Jupyter Notebook | Development and experimentation |
| ODBC | Power BI connectivity to DuckDB |

## Project Architecture

```text
Synthetic Telemetry Data
          |
          v
     Raw CSV Files
          |
          v
 Python / Pandas
          |
          v
 Data Cleaning & Validation
          |
          v
       ETL Pipeline
 Extract -> Transform -> Validate -> Load
          |
          v
      DuckDB Database
          |
          v
     SQL Analytics
          |
          v
   Analytics Tables
          |
          v
      Power BI
          |
          v
 Interactive Dashboards
```

## Dataset Overview

The project uses five synthetic telemetry datasets covering October 2026.

| Dataset | Records | Description |
|---|---:|---|
| AppRequests | 30,000 | Application request activity |
| AppDependencies | 30,000 | External and internal dependency calls |
| AppExceptions | 483 | Application exceptions |
| AppTraces | 30,483 | Application trace events |
| AppUsers | 2,000 | Synthetic user information |
| **Total** | **92,966** | **Across five datasets** |

Both raw and cleaned CSV files are included in the repository.

## ETL Pipeline

The Python ETL workflow follows four stages:

1. **Extract:** Read the raw telemetry datasets.
2. **Transform:** Clean and prepare the data, including deriving request date and hour fields.
3. **Validate:** Check data quality, unique identifiers, missing values, duration values, and referential integrity.
4. **Load:** Load the processed datasets into DuckDB curated tables.

The pipeline completed with **19 out of 19 validation checks passing** during project development.

## Database Design

The DuckDB database contains 13 tables:

**Raw tables**
- AppRequests
- AppDependencies
- AppExceptions
- AppTraces
- AppUsers

**Curated tables**
- curated_AppRequests
- curated_AppDependencies
- curated_AppExceptions
- curated_AppTraces
- curated_AppUsers

**Analytics tables**
- analytics_ServicePerformance
- analytics_ApiPerformance
- analytics_HourlyTraffic

The analytics tables are used as the primary data sources for the Power BI dashboard.

## Key Analytical Findings

The analysis identified several areas worth investigating:

- **OrderService** recorded the highest service failure rate at 2.31%, with 171 failed requests.
- **ProductService** handled the highest request volume, with 7,525 requests.
- The `/api/orders/create` endpoint had a 2.47% failure rate within OrderService.
- A concentrated latency spike occurred in OrderService on October 19, particularly during the 14:00–15:00 hours.
- The slowest observed OrderService request took 5,979 ms.
- OrderDB recorded the highest average dependency latency at 96.26 ms and a maximum of 7,011 ms.
- PaymentAPI recorded the highest dependency failure rate at 1.40%.

These findings identify investigation priorities rather than proven production root causes. The telemetry is synthetic, and dependency/request timing differences do not establish causation.

## Power BI Dashboard

The Power BI report contains three analytical pages:

1. **Service Performance**
   - Total requests and failed requests
   - Average latency
   - Overall failure rate
   - Service-level performance comparisons

2. **API Performance**
   - API request volume
   - Average response time
   - Maximum response time
   - API failure rates
   - Service filtering

3. **Hourly Traffic Analysis**
   - Hourly request volume
   - Failed requests by hour
   - Hourly failure rate
   - Average response time trends

## Repository Structure

```text
Application Telemetry Analytics/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── database/
│   └── telemetry.duckdb
│
├── docs/
│   ├── architecture.md
│   ├── business_requirement.md
│   └── data_dictionary.md
│
├── notebooks/
│   ├── 01_synthetic_telemetry_generation.ipynb
│   ├── 02_data_cleaning.ipynb
│   ├── 03_loading_data_in_database.ipynb
│   ├── 04_SQL_Analysis.ipynb
│   ├── 05_building_etl_pipeline.ipynb
│   ├── 06_telemetry_analysis.ipynb
│   ├── 07_connecting_powerbi_odbc_duckdb.ipynb
│   └── 08_Documentation.ipynb
│
├── powerbi/
│   └── Application_telemetry_Analytics.pbix
│
├── src/
│   ├── data_profile.py
│   ├── extract.py
│   ├── transform.py
│   ├── validate.py
│   ├── load.py
│   ├── pipeline.py
│   └── verify.py
│
├── docs/
├── .gitignore
└── README.md
```

## Getting Started

### 1. Clone the repository

```bash
git clone <your-github-repository-url>
cd Application-Telemetry-Analytics
```

### 2. Create a Python virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

### 3. Install dependencies

Install the Python packages required by the notebooks and pipeline:

```bash
pip install pandas duckdb numpy matplotlib j