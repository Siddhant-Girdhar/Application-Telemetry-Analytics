
from extract import extract_data
from transform import transform_data


def validate_data(datasets):

    validation_results = []

    def check(description, condition):
        status = bool(condition)

        validation_results.append({
            "Check": description,
            "Status": "PASS" if status else "FAIL"
        })

    # 1. Null validation
    for name, df in datasets.items():

        null_count = int(df.isnull().sum().sum())

        check(
            f"{name}: No missing values",
            null_count == 0
        )

    # 2. Primary key uniqueness
    primary_keys = {
        "AppDependencies": "DependencyId",
        "AppExceptions": "ExceptionId",
        "AppRequests": "RequestId",
        "AppTraces": "TraceId",
        "AppUsers": "UserId"
    }

    for name, key in primary_keys.items():

        duplicate_count = int(
            datasets[name][key].duplicated().sum()
        )

        check(
            f"{name}: Unique {key}",
            duplicate_count == 0
        )

    # 3. Business rule validation
    for name in ["AppRequests", "AppDependencies"]:

        negative_durations = int(
            (datasets[name]["DurationMs"] < 0).sum()
        )

        check(
            f"{name}: Non-negative durations",
            negative_durations == 0
        )

    # 4. Referential integrity
    request_ids = set(
        datasets["AppRequests"]["RequestId"]
    )

    user_ids = set(
        datasets["AppUsers"]["UserId"]
    )

    for name in [
        "AppDependencies",
        "AppExceptions",
        "AppTraces"
    ]:

        invalid_ids = int(
            (~datasets[name]["RequestId"].isin(request_ids)).sum()
        )

        check(
            f"{name}: RequestId references valid requests",
            invalid_ids == 0
        )

    invalid_users = int(
        (~datasets["AppRequests"]["UserId"].isin(user_ids)).sum()
    )

    check(
        "AppRequests: UserId references valid users",
        invalid_users == 0
    )

    # 5. Derived column validation
    requests = datasets["AppRequests"]

    correct_dates = (
        requests["RequestDate"]
        == requests["Timestamp"].dt.date
    ).all()

    check(
        "AppRequests: RequestDate consistency",
        correct_dates
    )

    correct_hours = (
        requests["RequestHour"]
        == requests["Timestamp"].dt.hour
    ).all()

    check(
        "AppRequests: RequestHour consistency",
        correct_hours
    )

    check(
        "AppRequests: RequestHour within 0-23",
        requests["RequestHour"].between(0, 23).all()
    )

    # Display results
    print("\nDATA VALIDATION REPORT")
    print("=" * 65)

    for result in validation_results:

        print(
            f"{result['Status']:6} | {result['Check']}"
        )

    passed = sum(
        r["Status"] == "PASS"
        for r in validation_results
    )

    failed = sum(
        r["Status"] == "FAIL"
        for r in validation_results
    )

    print("=" * 65)
    print(f"Total checks : {len(validation_results)}")
    print(f"Passed       : {passed}")
    print(f"Failed       : {failed}")

    if failed > 0:
        raise ValueError(
            "Data validation failed. Pipeline cannot proceed."
        )

    print("\nAll validation checks passed!")

    return validation_results


if __name__ == "__main__":

    extracted = extract_data()

    transformed = transform_data(extracted)

    validate_data(transformed)
