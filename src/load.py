
from pathlib import Path
import duckdb

from extract import extract_data
from transform import transform_data
from validate import validate_data


PROJECT_PATH = Path(
    r"C:\Users\siddh\Documents\PROJECTS\Application Telemetry Analytics"
)

DB_PATH = PROJECT_PATH / "database" / "telemetry.duckdb"


def load_data(datasets):

    con = duckdb.connect(str(DB_PATH))

    try:
        print("\nLOAD STAGE STARTED")

        con.execute("BEGIN TRANSACTION").fetchall()

        for name, df in datasets.items():

            table_name = f"curated_{name}"
            dataframe_name = f"df_{name}"

            print(f"\nLoading {table_name}...")

            con.register(dataframe_name, df)

            con.execute(
                f"""
                CREATE OR REPLACE TABLE {table_name}
                AS SELECT * FROM {dataframe_name}
                """
            ).fetchall()

            con.unregister(dataframe_name)

            row_count = con.execute(
                f"SELECT COUNT(*) FROM {table_name}"
            ).fetchall()[0][0]

            if row_count != len(df):
                raise ValueError(
                    f"Row count mismatch: {table_name}"
                )

            print(f"Successfully loaded {row_count} rows")

        con.execute("COMMIT").fetchall()

        print("\nAll curated tables loaded successfully!")

    except Exception as e:

        con.execute("ROLLBACK").fetchall()

        print(f"\nLOAD FAILED: {e}")

        raise

    finally:
        con.close()
        print("Database connection closed.")


if __name__ == "__main__":

    print("APPLICATION TELEMETRY ETL PIPELINE")

    extracted = extract_data()

    transformed = transform_data(extracted)

    validate_data(transformed)

    load_data(transformed)

    print("\nETL PIPELINE COMPLETED SUCCESSFULLY!")
