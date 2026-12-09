
from extract import extract_data
from transform import transform_data
from validate import validate_data
from load import load_data


def run_pipeline():

    print("\n================================")
    print(" APPLICATION TELEMETRY ETL")
    print("================================")

    # 1. Extract
    print("\nSTEP 1: EXTRACT")
    extracted_data = extract_data()
    print("Extraction completed successfully!")

    # 2. Transform
    print("\nSTEP 2: TRANSFORM")
    transformed_data = transform_data(extracted_data)
    print("Transformation completed successfully!")

    # 3. Validate
    print("\nSTEP 3: VALIDATE")
    validate_data(transformed_data)
    print("Validation completed successfully!")

    # 4. Load
    print("\nSTEP 4: LOAD")
    load_data(transformed_data)
    print("Loading completed successfully!")

    print("\n================================")
    print(" ETL PIPELINE COMPLETED!")
    print("================================")


if __name__ == "__main__":
    run_pipeline()
