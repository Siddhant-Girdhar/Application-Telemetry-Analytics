import duckdb
from pathlib import Path

db_path = Path(
    r"C:\Users\siddh\Documents\PROJECTS\Application Telemetry Analytics\database\telemetry.duckdb"
)

con = duckdb.connect(str(db_path), read_only=True)

print("DATABASE TABLES")
print(con.execute("SHOW TABLES").fetchdf())

print("\nCURATED TABLE ROW COUNTS")

for table in [
    "curated_AppDependencies",
    "curated_AppExceptions",
    "curated_AppRequests",
    "curated_AppTraces",
    "curated_AppUsers"
]:
    count = con.execute(
        f"SELECT COUNT(*) FROM {table}"
    ).fetchone()[0]

    print(f"{table}: {count}")

con.close()