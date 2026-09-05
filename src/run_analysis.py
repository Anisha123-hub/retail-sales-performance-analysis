import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
RAW_PATH = BASE_DIR / "data" / "raw" / "retail_sales_raw.csv"
PROCESSED_PATH = BASE_DIR / "data" / "processed" / "retail_sales_cleaned.csv"
OUTPUT_DIR = BASE_DIR / "outputs"
CHART_DIR = OUTPUT_DIR / "charts"

OUTPUT_DIR.mkdir(exist_ok=True)
CHART_DIR.mkdir(exist_ok=True)


def load_data(path: Path) -> pd.DataFrame:
    """Load raw sales data."""
    return pd.read_csv(path)


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """Clean raw retail sales data and create analysis-ready columns."""
    clean = df.copy()

    # Standardise column names
    clean.columns = [c.strip().lower().replace(" ", "_").replace("-", "_") for c in clean.columns]

    # Remove leading/trailing spaces in text columns
    for col in clean.select_dtypes(include="object").columns:
        clean[col] = clean[col].astype(str).str.strip()

    # Convert placeholder strings back to missing values
    clean = clean.replace({"nan": np.nan, "None": np.nan})

    # Standardise text values
    clean["category"] = clean["category"].str.title()
    clean["region"] = clean["region"].str.title()

    # Fill missing low-risk categorical fields
    clean["segment"] = clean["segment"].fillna("Unknown")
    clean["city"] = clean["city"].fillna("Unknown")

    # Remove fully duplicated rows
    clean = clean.drop_duplicates()

    # Convert dates and numeric columns
    clean["order_date"] = pd.to_datetime(clean["order_date"], dayfirst=True)
    clean["ship_date"] = pd.to_datetime(clean["ship_date"], dayfirst=True)

    numeric_columns = ["unit_price", "cost_per_unit", "quantity", "discount"]
    for col in numeric_columns:
        clean[col] = pd.to_numeric(clean[col], errors="coerce")

    # Create calculated fields
    clean["gross_sales"] = clean["unit_price"] * clean["quantity"]
    clean["revenue"] = clean["gross_sales"] * (1 - clean["discount"])
    clean["total_cost"] = clean["cost_per_unit"] * clean["quantity"]
    clean["profit"] = clean["revenue"] - clean["total_cost"]
    clean["profit_margin"] = clean["profit"] / clean["revenue"]
    clean["shipping_days"] = (clean["ship_date"] - clean["order_date"]).dt.days
    clean["order_month"] = clean["order_date"].dt.to_period("M").astype(str)
    clean["profit_status"] = np.where(clean["profit"] >= 0, "Profit", "Loss")
    clean["high_value_order"] = np.where(clean["revenue"] >= 500, "High Value", "Normal")

    number_cols = clean.select_dtypes(include="number").columns
    clean[number_cols] = clean[number_cols].round(2)
    return clean


def analyse_data(clean: pd.DataFrame) -> None:
    """Create summary tables and charts."""
    region_sales = clean.groupby("region", as_index=False)["revenue"].sum().sort_values("revenue", ascending=False)
    category_profit = clean.groupby("category", as_index=False)["profit"].sum().sort_values("profit", ascending=False)
    monthly_sales = clean.groupby("order_month", as_index=False)["revenue"].sum().sort_values("order_month")
    discount_status = clean.groupby("profit_status", as_index=False).agg(avg_discount=("discount", "mean"), orders=("order_id", "count"))
    top_products = clean.groupby("product_name", as_index=False).agg(revenue=("revenue", "sum"), profit=("profit", "sum")).sort_values("revenue", ascending=False).head(10)

    region_sales.to_csv(OUTPUT_DIR / "revenue_by_region.csv", index=False)
    category_profit.to_csv(OUTPUT_DIR / "profit_by_category.csv", index=False)
    monthly_sales.to_csv(OUTPUT_DIR / "monthly_revenue_trend.csv", index=False)
    discount_status.to_csv(OUTPUT_DIR / "discount_by_profit_status.csv", index=False)
    top_products.to_csv(OUTPUT_DIR / "top_products.csv", index=False)

    plt.figure(figsize=(9, 5))
    plt.bar(region_sales["region"], region_sales["revenue"])
    plt.title("Revenue by Region")
    plt.xlabel("Region")
    plt.ylabel("Revenue (£)")
    plt.xticks(rotation=30, ha="right")
    plt.tight_layout()
    plt.savefig(CHART_DIR / "revenue_by_region.png", dpi=150)
    plt.close()

    plt.figure(figsize=(8, 5))
    plt.bar(category_profit["category"], category_profit["profit"])
    plt.title("Profit by Category")
    plt.xlabel("Category")
    plt.ylabel("Profit (£)")
    plt.xticks(rotation=20, ha="right")
    plt.tight_layout()
    plt.savefig(CHART_DIR / "profit_by_category.png", dpi=150)
    plt.close()

    plt.figure(figsize=(10, 5))
    plt.plot(monthly_sales["order_month"], monthly_sales["revenue"], marker="o")
    plt.title("Monthly Revenue Trend")
    plt.xlabel("Month")
    plt.ylabel("Revenue (£)")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig(CHART_DIR / "monthly_revenue_trend.png", dpi=150)
    plt.close()

    plt.figure(figsize=(7, 5))
    plt.bar(discount_status["profit_status"], discount_status["avg_discount"] * 100)
    plt.title("Average Discount by Profit Status")
    plt.xlabel("Profit Status")
    plt.ylabel("Average Discount (%)")
    plt.tight_layout()
    plt.savefig(CHART_DIR / "avg_discount_by_profit_status.png", dpi=150)
    plt.close()


def main() -> None:
    raw = load_data(RAW_PATH)
    clean = clean_data(raw)
    clean.to_csv(PROCESSED_PATH, index=False)
    analyse_data(clean)
    print("Analysis complete. Cleaned data and outputs saved.")


if __name__ == "__main__":
    main()
