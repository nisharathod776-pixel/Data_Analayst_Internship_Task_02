
import pandas as pd
import numpy as np
from pathlib import Path

# ============================================================
# RETAIL PROFITABILITY ANALYSIS
# STEP 2: SALES AND MARGIN CALCULATIONS
# ============================================================

# 1. PROJECT PATHS

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "output"

INPUT_FILE = DATA_DIR / "retail-sales-cleaned.csv"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


# 2. LOAD CLEANED DATASET

print("=" * 65)
print("RETAIL PROFITABILITY ANALYSIS")
print("=" * 65)

if not INPUT_FILE.exists():
    raise FileNotFoundError(
        f"Input dataset not found: {INPUT_FILE}"
    )

df = pd.read_csv(INPUT_FILE)

print("\nInput dataset loaded successfully.")
print("Total records:", len(df))


# 3. CHECK REQUIRED COLUMNS

required_columns = [
    "order_id",
    "date",
    "region",
    "category",
    "quantity",
    "unit_price",
    "unit_cost",
    "returned"
]

missing_columns = [
    column for column in required_columns
    if column not in df.columns
]

if missing_columns:
    raise ValueError(
        f"Missing required columns: {missing_columns}"
    )

print("\nRequired columns verified.")


# 4. DATA VALIDATION

if df[required_columns].isnull().any().any():
    raise ValueError(
        "Missing values detected in required columns."
    )

if not df["returned"].isin([0, 1]).all():
    raise ValueError(
        "Invalid returned values. Only 0 and 1 are allowed."
    )

numeric_columns = [
    "quantity",
    "unit_price",
    "unit_cost"
]

for column in numeric_columns:

    df[column] = pd.to_numeric(
        df[column],
        errors="raise"
    )

    if not np.isfinite(df[column]).all():
        raise ValueError(
            f"Invalid numeric values in {column}."
        )

if (df["quantity"] <= 0).any():
    raise ValueError(
        "Quantity must be greater than zero."
    )

if (df["unit_price"] < 0).any():
    raise ValueError(
        "Unit price cannot be negative."
    )

if (df["unit_cost"] < 0).any():
    raise ValueError(
        "Unit cost cannot be negative."
    )

print("Data validation passed.")


# 5. DATE CONVERSION

df["date"] = pd.to_datetime(
    df["date"],
    errors="coerce"
)

if df["date"].isnull().any():
    raise ValueError(
        "Invalid dates detected in dataset."
    )

df["month"] = df["date"].dt.to_period("M").astype(str)


# 6. APPLY RETURNED TRANSACTION RULE

# returned = 0: Include in financial calculations
# returned = 1: Exclude from sales and cost

df["net_sales"] = np.where(
    df["returned"] == 0,
    df["quantity"] * df["unit_price"],
    0
)

df["cost"] = np.where(
    df["returned"] == 0,
    df["quantity"] * df["unit_cost"],
    0
)

df["gross_profit"] = (
    df["net_sales"] - df["cost"]
)

df["gross_margin_pct"] = np.where(
    df["net_sales"] > 0,
    (df["gross_profit"] / df["net_sales"]) * 100,
    0
)


# 7. FUNCTION TO CREATE PROFITABILITY REPORTS

def create_profitability_report(data, group_column):

    report = (
        data.groupby(group_column, as_index=False)
        .agg(
            total_transactions=("order_id", "size"),
            returned_transactions=("returned", "sum"),
            net_sales=("net_sales", "sum"),
            total_cost=("cost", "sum"),
            gross_profit=("gross_profit", "sum")
        )
    )

    # Calculate gross margin from aggregated totals

    report["gross_margin_pct"] = np.where(
        report["net_sales"] > 0,
        (
            report["gross_profit"] /
            report["net_sales"]
        ) * 100,
        0
    )

    # Calculate transaction return rate

    report["return_rate_pct"] = np.where(
        report["total_transactions"] > 0,
        (
            report["returned_transactions"] /
            report["total_transactions"]
        ) * 100,
        0
    )

    report = report.round(2)

    return report


# 8. MONTHLY PROFITABILITY ANALYSIS

monthly_report = create_profitability_report(
    df,
    "month"
)


# 9. CATEGORY-WISE PROFITABILITY ANALYSIS

category_report = create_profitability_report(
    df,
    "category"
)


# 10. REGION-WISE PROFITABILITY ANALYSIS

region_report = create_profitability_report(
    df,
    "region"
)


# 11. OVERALL BUSINESS SUMMARY

overall_summary = pd.DataFrame({
    "metric": [
        "Total Transactions",
        "Returned Transactions",
        "Non-Returned Transactions",
        "Net Sales",
        "Total Cost",
        "Gross Profit",
        "Gross Margin %",
        "Return Rate %"
    ],

    "value": [
        len(df),
        int(df["returned"].sum()),
        int((df["returned"] == 0).sum()),
        df["net_sales"].sum(),
        df["cost"].sum(),
        df["gross_profit"].sum(),
        (
            df["gross_profit"].sum() /
            df["net_sales"].sum() * 100
            if df["net_sales"].sum() > 0 else 0
        ),
        df["returned"].mean() * 100
    ]
})

overall_summary["value"] = (
    overall_summary["value"].round(2)
)


# 12. SAVE ANALYSIS OUTPUTS

df.to_csv(
    OUTPUT_DIR / "profitability_detail.csv",
    index=False
)

overall_summary.to_csv(
    OUTPUT_DIR / "overall_summary.csv",
    index=False
)

monthly_report.to_csv(
    OUTPUT_DIR / "monthly_profitability.csv",
    index=False
)

category_report.to_csv(
    OUTPUT_DIR / "category_profitability.csv",
    index=False
)

region_report.to_csv(
    OUTPUT_DIR / "region_profitability.csv",
    index=False
)


# 13. DISPLAY RESULTS

print("\n" + "=" * 65)
print("OVERALL PROFITABILITY SUMMARY")
print("=" * 65)

print(overall_summary.to_string(index=False))


print("\n" + "=" * 65)
print("MONTHLY PROFITABILITY")
print("=" * 65)

print(monthly_report.to_string(index=False))


print("\n" + "=" * 65)
print("CATEGORY-WISE PROFITABILITY")
print("=" * 65)

print(category_report.to_string(index=False))


print("\n" + "=" * 65)
print("REGION-WISE PROFITABILITY")
print("=" * 65)

print(region_report.to_string(index=False))


# 14. FINAL COMPLETION MESSAGE

print("\n" + "=" * 65)
print("PROFITABILITY ANALYSIS COMPLETED")
print("=" * 65)

print("\nGenerated output files:")

for file in OUTPUT_DIR.glob("*.csv"):
    print("-", file.name)

print("\nAll profitability reports saved successfully.")
