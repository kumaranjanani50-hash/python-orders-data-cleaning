
import pandas as pd
import re
from pathlib import Path

# File paths
INPUT_FILE = "messy-orders-sample.csv"
OUTPUT_FILE = "orders_clean.csv"
REPORT_FILE = "cleaning_report.txt"


# 1. Clean text values
def clean_text(value):
    if pd.isna(value):
        return value

    value = str(value).strip()
    value = re.sub(r"\s+", " ", value)

    return value


# 2. Standardize city names
def clean_city(value):
    value = clean_text(value)

    if pd.isna(value):
        return value

    city_map = {
        "pondicherry": "Puducherry",
        "puducherry": "Puducherry",
        "bangalore": "Bengaluru",
        "bengaluru": "Bengaluru",
        "madras": "Chennai",
        "chennai": "Chennai",
        "bombay": "Mumbai",
        "mumbai": "Mumbai"
    }

    return city_map.get(value.lower(), value.title())


# 3. Clean order status
def clean_status(value):
    value = clean_text(value)

    if pd.isna(value):
        return value

    status_map = {
        "delivered": "Delivered",
        "deliver": "Delivered",
        "complete": "Delivered",
        "completed": "Delivered",
        "pending": "Pending",
        "processing": "Processing",
        "cancelled": "Cancelled",
        "canceled": "Cancelled",
        "cancel": "Cancelled",
        "returned": "Returned"
    }

    return status_map.get(value.lower(), value.title())


# 4. Clean dates
def clean_date(value):
    if pd.isna(value):
        return pd.NaT

    return pd.to_datetime(
        value,
        format="mixed",
        dayfirst=True,
        errors="coerce"
    )


# 5. Clean numeric values
def clean_number(value):
    if pd.isna(value):
        return pd.NA

    value = str(value).strip()

    if value.lower() in ["", "na", "n/a", "null", "none", "-"]:
        return pd.NA

    value = re.sub(r"[₹$Rs,]", "", value, flags=re.IGNORECASE)

    try:
        return float(value)
    except ValueError:
        return pd.NA


# 6. Main cleaning function
def clean_orders(df):

    df = df.copy()

    # Clean column names
    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )

    # Clean text columns
    for column in df.columns:
        if df[column].dtype == "object":
            df[column] = df[column].apply(clean_text)

    # Clean city
    if "city" in df.columns:
        df["city"] = df["city"].apply(clean_city)

    # Clean status
    if "status" in df.columns:
        df["status"] = df["status"].apply(clean_status)

    # Clean dates
    for column in df.columns:
        if "date" in column:
            df[column] = df[column].apply(clean_date)

    # Clean numeric columns
    
# Clean numeric columns
    for column in df.columns:
        if column in [
        "price",
        "amount",
        "total",
        "quantity",
        "unit_price_inr"
    ]:
            df[column] = df[column].apply(clean_number)
            df[column] = pd.to_numeric(df[column], errors="coerce")


    # Remove exact duplicate rows
    df = df.drop_duplicates()

    # Handle missing quantity
    if "quantity" in df.columns:
        df["quantity"] = df["quantity"].fillna(1)

    return df


# 7. Generate cleaning report
def generate_report(original, cleaned):

    report = []

    report.append("ORDERS DATA CLEANING REPORT")
    report.append("=" * 35)

    report.append(f"Rows before cleaning: {len(original)}")
    report.append(f"Rows after cleaning: {len(cleaned)}")
    report.append(
        f"Duplicate rows removed: {len(original) - len(cleaned)}"
    )

    report.append("\nMissing values before cleaning:")

    for column in original.columns:
        missing = original[column].isna().sum()
        report.append(f"{column}: {missing}")

    report.append("\nMissing values after cleaning:")

    for column in cleaned.columns:
        missing = cleaned[column].isna().sum()
        report.append(f"{column}: {missing}")

    report.append("\nREVENUE BY CITY - DELIVERED ORDERS")

    delivered = cleaned[
        cleaned["status"] == "Delivered"
    ].copy()

    delivered["revenue"] = (
        delivered["quantity"] *
        delivered["unit_price_inr"]
    )

    revenue = delivered.groupby("city")["revenue"].sum()

    report.append(revenue.to_string())

    report.append(
        f"\nTotal delivered revenue: Rs. {revenue.sum():,.2f}"
    )
    return "\n".join(report)


# 8. Run the project
def main():

    print("Loading messy orders file...")

    original = pd.read_csv(INPUT_FILE)

    print("\nOriginal data:")
    print(original.head())

    print("\nData problems:")
    print("Duplicate rows:", original.duplicated().sum())
    print("Missing values:\n", original.isna().sum())

    cleaned = clean_orders(original)

    cleaned.to_csv(OUTPUT_FILE, index=False)

    report = generate_report(original, cleaned)

    with open(REPORT_FILE, "w", encoding="utf-8") as file:
        file.write(report)

    print("\n", report)

    print("\nCleaned CSV saved successfully!")
    print("Report saved successfully!")


if __name__ == "__main__":
    main()
