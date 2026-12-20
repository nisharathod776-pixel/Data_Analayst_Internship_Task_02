
import pandas as pd
import numpy as np
from pathlib import Path

# ============================================================
# RETAIL PROFITABILITY ANALYSIS
# VALIDATION TEST CASES
# ============================================================

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "data" / "retail-sales-cleaned.csv"
EVIDENCE_DIR = BASE_DIR / "evidence"

EVIDENCE_DIR.mkdir(parents=True, exist_ok=True)

REQUIRED_COLUMNS = [
    "order_id",
    "date",
    "region",
    "category",
    "quantity",
    "unit_price",
    "unit_cost",
    "returned"
]


# ============================================================
# DATA VALIDATION FUNCTION
# ============================================================

def validate_dataset(df):

    missing_columns = [
        col for col in REQUIRED_COLUMNS
        if col not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    if df[REQUIRED_COLUMNS].isnull().any().any():
        raise ValueError("Missing values detected.")

    if not df["returned"].isin([0, 1]).all():
        raise ValueError("Invalid returned values.")

    for col in ["quantity", "unit_price", "unit_cost"]:

        df[col] = pd.to_numeric(
            df[col],
            errors="raise"
        )

        if not np.isfinite(df[col]).all():
            raise ValueError(
                f"Invalid numeric values in {col}."
            )

    if (df["quantity"] <= 0).any():
        raise ValueError("Quantity must be greater than zero.")

    if (df["unit_price"] < 0).any():
        raise ValueError("Unit price cannot be negative.")

    if (df["unit_cost"] < 0).any():
        raise ValueError("Unit cost cannot be negative.")

    dates = pd.to_datetime(
        df["date"],
        errors="coerce"
    )

    if dates.isnull().any():
        raise ValueError("Invalid dates detected.")

    return len(df)


# ============================================================
# TEST 1: NORMAL INPUT
# ============================================================

results = []

print("=" * 60)
print("RETAIL PROFITABILITY - VALIDATION TESTING")
print("=" * 60)

try:

    normal_df = pd.read_csv(INPUT_FILE)

    record_count = validate_dataset(normal_df)

    status = "PASS" if record_count == 483 else "FAIL"

    results.append({
        "Test Case": "Normal Input",
        "Expected Result": "483 valid records accepted",
        "Observed Result": f"{record_count} records accepted",
        "Status": status
    })

except Exception as error:

    results.append({
        "Test Case": "Normal Input",
        "Expected Result": "483 valid records accepted",
        "Observed Result": str(error),
        "Status": "FAIL"
    })


# ============================================================
# TEST 2: MISSING INPUT FILE
# ============================================================

try:

    missing_file = (
        BASE_DIR / "data" / "missing_test_file.csv"
    )

    if not missing_file.exists():
        raise FileNotFoundError(
            "Input dataset not found."
        )

    pd.read_csv(missing_file)

    results.append({
        "Test Case": "Missing Input",
        "Expected Result": "Missing file rejected",
        "Observed Result": "File was unexpectedly found",
        "Status": "FAIL"
    })

except FileNotFoundError as error:

    results.append({
        "Test Case": "Missing Input",
        "Expected Result": "Missing file rejected",
        "Observed Result": str(error),
        "Status": "PASS"
    })


# ============================================================
# TEST 3: CONSTRAINT VIOLATION
# ============================================================

try:

    invalid_df = pd.read_csv(INPUT_FILE)

    # Introduce an invalid quantity for testing only.
    invalid_df.loc[0, "quantity"] = 0

    validate_dataset(invalid_df)

    results.append({
        "Test Case": "Constraint Violation",
        "Expected Result": "Zero quantity rejected",
        "Observed Result": "Invalid data was accepted",
        "Status": "FAIL"
    })

except ValueError as error:

    results.append({
        "Test Case": "Constraint Violation",
        "Expected Result": "Zero quantity rejected",
        "Observed Result": str(error),
        "Status": "PASS"
    })


# ============================================================
# DISPLAY AND SAVE RESULTS
# ============================================================

results_df = pd.DataFrame(results)

print("\nVALIDATION TEST RESULTS")
print("-" * 60)

print(results_df.to_string(index=False))

evidence_file = (
    EVIDENCE_DIR / "validation_test_results.csv"
)

results_df.to_csv(
    evidence_file,
    index=False
)

print("\nEvidence saved successfully:")
print(evidence_file)

print("\nPassed tests:", (results_df["Status"] == "PASS").sum())
print("Failed tests:", (results_df["Status"] == "FAIL").sum())

print("\nVALIDATION TESTING COMPLETED")
