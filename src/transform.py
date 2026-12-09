
import pandas as pd
from extract import extract_data


def transform_data(datasets):
    """
    Transform extracted telemetry datasets.
    Returns a new dictionary of transformed DataFrames.
    """

    transformed = {}

    # Work on copies so extracted source data remains unchanged
    for name, df in datasets.items():
        transformed[name] = df.copy()

    # 1. Convert telemetry timestamps
    timestamp_datasets = [
        "AppDependencies",
        "AppExceptions",
        "AppRequests",
        "AppTraces"
    ]

    for name in timestamp_datasets:
        transformed[name]["Timestamp"] = pd.to_datetime(
            transformed[name]["Timestamp"],
            format="%Y-%m-%d %H:%M:%S",
            errors="raise"
        )

    # 2. Convert user signup dates
    transformed["AppUsers"]["SignupDate"] = pd.to_datetime(
        transformed["AppUsers"]["SignupDate"],
        format="%Y-%m-%d",
        errors="raise"
    )

    # 3. Standardize whitespace in categorical columns
    categorical_columns = {
        "AppDependencies": [
            "ServiceName", "DependencyName", "DependencyType"
        ],
        "AppExceptions": [
            "ServiceName", "ExceptionType", "Severity"
        ],
        "AppRequests": [
            "ServiceName", "ApiName", "HttpMethod", "Region"
        ],
        "AppTraces": [
            "ServiceName", "Severity", "OperationName"
        ],
        "AppUsers": [
            "Region", "UserSegment", "Platform"
        ]
    }

    for name, columns in categorical_columns.items():
        for column in columns:
            transformed[name][column] = (
                transformed[name][column].str.strip()
            )

    # 4. Add analytical columns to AppRequests
    requests = transformed["AppRequests"]

    requests["RequestDate"] = requests["Timestamp"].dt.date
    requests["RequestHour"] = requests["Timestamp"].dt.hour

    return transformed


if __name__ == "__main__":

    extracted_data = extract_data()

    transformed_data = transform_data(extracted_data)

    print("\nTransformation Summary")

    for name, df in transformed_data.items():
        print(f"\n{name}")
        print(f"Shape: {df.shape}")
        print(f"Timestamp type: ", end="")

        if "Timestamp" in df.columns:
            print(df["Timestamp"].dtype)
        elif "SignupDate" in df.columns:
            print(df["SignupDate"].dtype)

    print("\nAppRequests analytical columns:")
    print(
        transformed_data["AppRequests"][
            ["Timestamp", "RequestDate", "RequestHour"]
        ].head()
    )
