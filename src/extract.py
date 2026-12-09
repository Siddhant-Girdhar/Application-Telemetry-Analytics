
from pathlib import Path
import pandas as pd


# Project directory
PROJECT_PATH = Path(
    r"C:\Users\siddh\Documents\PROJECTS\Application Telemetry Analytics"
)

RAW_DATA_PATH = PROJECT_PATH / "data" / "raw"


def extract_data():
    """
    Extract all raw telemetry CSV files
    and return them as Pandas DataFrames.
    """

    datasets = {}

    csv_files = list(RAW_DATA_PATH.glob("*.csv"))

    for file_path in csv_files:

        dataset_name = file_path.stem

        print(f"Extracting: {file_path.name}")

        df = pd.read_csv(file_path)

        datasets[dataset_name] = df

        print(f"Rows extracted: {len(df)}")

    return datasets


if __name__ == "__main__":

    extracted_data = extract_data()

    print("\nExtraction Summary")

    for name, df in extracted_data.items():
        print(f"{name}: {df.shape}")
