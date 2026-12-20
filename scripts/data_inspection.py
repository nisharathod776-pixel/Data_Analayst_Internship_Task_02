
import pandas as pd
from pathlib import Path

# ============================================================
# RETAIL PROFITABILITY ANALYSIS
# STEP 1: INITIAL DATA INSPECTION AND PROFILING
# ============================================================

# 1. PROJECT DIRECTORY AND FILE PATHS

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data"

raw_path = DATA_DIR / "retail-sales-raw.csv"
clean_path = DATA_DIR / "retail-sales-cleaned.csv"
dictionary_path = DATA_DIR / "data-dictionary.csv"


# 2. CHECK FILE AVAILABILITY

print("=" * 65)
print("RETAIL PROFITABILITY - DATA INSPECTION")
print("=" * 65)

for file_path in [raw_path, clean_path, dictionary_path]:

    if not file_path.exists():
        raise FileNotFoundError(
            f"Required file not found: {file_path}"
        )

    print(f"File available: {file_path.name}")


# 3. LOAD DATASETS

raw_df = pd.read_csv(raw_path)
clean_df = pd.read_csv(clean_path)
dictionary_df = pd.read_csv(dictionary_path)


# 4. RAW DATASET INSPECTION

print("\n" + "=" * 65)
print("1. RAW DATASET INSPECTION")
print("=" * 65)

print("\nDataset shape:")
print(raw_df.shape)

print("\nColumn names:")
print(raw_df.columns.tolist())

print("\nData types:")
print(raw_df.dtypes)

print("\nMissing values:")
print(raw_df.isnull().sum())

print("\nTotal missing values:")
print(raw_df.isnull().sum().sum())

print("\nDuplicate rows:")
print(raw_df.duplicated().sum())

print("\nFirst five records:")
print(raw_df.head())


# 5. CLEANED DATASET INSPECTION

print("\n" + "=" * 65)
print("2. CLEANED DATASET INSPECTION")
print("=" * 65)

print("\nDataset shape:")
print(clean_df.shape)

print("\nColumn names:")
print(clean_df.columns.tolist())

print("\nData types:")
print(clean_df.dtypes)

print("\nMissing values:")
print(clean_df.isnull().sum())

print("\nTotal missing values:")
print(clean_df.isnull().sum().sum())

print("\nDuplicate rows:")
print(clean_df.duplicated().sum())

print("\nFirst five records:")
print(clean_df.head())


# 6. DATA DICTIONARY INSPECTION

print("\n" + "=" * 65)
print("3. DATA DICTIONARY")
print("=" * 65)

print(dictionary_df.to_string(index=False))


# 7. CATEGORICAL DATA ANALYSIS

print("\n" + "=" * 65)
print("4. CATEGORICAL DATA ANALYSIS")
print("=" * 65)

categorical_columns = [
    "region",
    "category",
    "returned"
]

for column in categorical_columns:

    if column in clean_df.columns:

        print(f"\nColumn: {column}")

        print("Unique values:")
        print(clean_df[column].unique())

        print("\nValue counts:")
        print(clean_df[column].value_counts(dropna=False))


# 8. DATE RANGE ANALYSIS

print("\n" + "=" * 65)
print("5. DATE RANGE ANALYSIS")
print("=" * 65)

clean_df["date"] = pd.to_datetime(
    clean_df["date"],
    errors="coerce"
)

print("\nEarliest date:")
print(clean_df["date"].min())

print("\nLatest date:")
print(clean_df["date"].max())

print("\nInvalid date records:")
print(clean_df["date"].isna().sum())

print("\nMonthly transaction counts:")

monthly_counts = (
    clean_df.dropna(subset=["date"])
    .groupby(clean_df["date"].dt.to_period("M"))
    .size()
)

print(monthly_counts)


# 9. NUMERICAL DATA ANALYSIS

print("\n" + "=" * 65)
print("6. NUMERICAL DATA ANALYSIS")
print("=" * 65)

numeric_columns = [
    "quantity",
    "unit_price",
    "unit_cost",
    "sales_amount"
]

for column in numeric_columns:

    if column in clean_df.columns:

        print(f"\nColumn: {column}")

        print("Minimum:", clean_df[column].min())
        print("Maximum:", clean_df[column].max())
        print("Mean:", clean_df[column].mean())

        print(
            "Zero values:",
            (clean_df[column] == 0).sum()
        )

        print(
            "Negative values:",
            (clean_df[column] < 0).sum()
        )


# 10. RETURNED TRANSACTION SUMMARY

print("\n" + "=" * 65)
print("7. RETURNED TRANSACTION SUMMARY")
print("=" * 65)

if "returned" in clean_df.columns:

    print("\nReturned transaction counts:")

    print(clean_df["returned"].value_counts())

    returned_count = (clean_df["returned"] == 1).sum()

    total_count = len(clean_df)

    return_rate = (
        returned_count / total_count * 100
        if total_count > 0 else 0
    )

    print("\nTotal transactions:", total_count)
    print("Returned transactions:", returned_count)
    print(f"Return rate: {return_rate:.2f}%")


# 11. EXISTING SALES AMOUNT VALIDATION

print("\n" + "=" * 65)
print("8. EXISTING SALES AMOUNT VALIDATION")
print("=" * 65)

required_columns = [
    "quantity",
    "unit_price",
    "returned",
    "sales_amount"
]

if all(column in clean_df.columns for column in required_columns):

    expected_sales = (
        clean_df["quantity"] * clean_df["unit_price"]
    ).where(clean_df["returned"] == 0, 0)

    difference = (
        clean_df["sales_amount"] - expected_sales
    ).abs()

    matching_rows = (difference < 0.01).sum()

    mismatching_rows = (difference >= 0.01).sum()

    print("\nMatching sales records:", matching_rows)
    print("Mismatching sales records:", mismatching_rows)

    print(
        "Sales calculation check:",
        "PASSED" if mismatching_rows == 0 else "REQUIRES REVIEW"
    )


# 12. INSPECTION SUMMARY

print("\n" + "=" * 65)
print("9. FINAL INSPECTION SUMMARY")
print("=" * 65)

print("Raw dataset records:", len(raw_df))
print("Cleaned dataset records:", len(clean_df))

print(
    "Raw duplicate records:",
    raw_df.duplicated().sum()
)

print(
    "Cleaned duplicate records:",
    clean_df.duplicated().sum()
)

print(
    "Cleaned dataset missing values:",
    clean_df.isnull().sum().sum()
)

print("\nDATA INSPECTION COMPLETED")
print("=" * 65)
