
import pandas as pd
import numpy as np

SALES_PATH = "data/sales.csv"


def load_sales():
    df = pd.read_csv(SALES_PATH)

    print("\n--- Data Cleaning: Sales ---")

    original_count = len(df)

    # Step 1: Remove extra spaces
    text_columns = ["Sale_ID", "Product_ID"]

    for col in text_columns:
        df[col] = df[col].astype("string").str.strip()
        df[col] = df[col].replace("", pd.NA)

    # Step 2: Convert date into proper date format
    df["Sale_Date"] = pd.to_datetime(
        df["Sale_Date"], errors="coerce"
    )

    # Step 3: Convert quantity into numeric format
    df["Quantity_Sold"] = pd.to_numeric(
        df["Quantity_Sold"], errors="coerce"
    )

    # Step 4: Remove records with missing or invalid values
    missing_count = df[
        ["Sale_ID", "Sale_Date", "Product_ID", "Quantity_Sold"]
    ].isnull().any(axis=1).sum()

    df = df.dropna(
        subset=["Sale_ID", "Sale_Date", "Product_ID", "Quantity_Sold"]
    )

    # Step 5: Remove duplicate Sale IDs
    duplicate_count = df.duplicated(
        subset=["Sale_ID"]
    ).sum()

    df = df.drop_duplicates(
        subset=["Sale_ID"], keep="first"
    )

    # Step 6: Remove zero or negative quantities
    invalid_mask = df["Quantity_Sold"] <= 0

    invalid_count = invalid_mask.sum()

    df = df[~invalid_mask].copy()

    # Step 7: Set correct data type
    df["Quantity_Sold"] = df["Quantity_Sold"].astype(int)

    cleaned_count = len(df)

    print("Original Records:", original_count)
    print("Missing/Invalid Records Removed:", missing_count)
    print("Duplicate Records Removed:", duplicate_count)
    print("Invalid Quantity Records Removed:", invalid_count)
    print("Cleaned Records:", cleaned_count)

    return df


def create_sales_analysis(products_df, sales_df):

    # Step 8: Remove sales with unknown Product IDs
    valid_product_ids = products_df["Product_ID"].astype("string").str.strip()

    sales_df["Product_ID"] = (
        sales_df["Product_ID"].astype("string").str.strip()
    )

    invalid_products = ~sales_df["Product_ID"].isin(valid_product_ids)

    invalid_product_count = invalid_products.sum()

    sales_df = sales_df[~invalid_products].copy()

    print("\nUnknown Product ID Records Removed:", invalid_product_count)
    print("Final Sales Records:", len(sales_df))

    # Merge sales and product data
    merged = sales_df.merge(
        products_df[
            ["Product_ID", "Product_Name", "Category", "Unit_Price"]
        ],
        on="Product_ID",
        how="left"
    )

    merged["Revenue"] = (
        merged["Quantity_Sold"] * merged["Unit_Price"]
    )

    print("\nTotal quantity sold:", int(np.sum(merged["Quantity_Sold"])))
    print("Total sales revenue:", round(merged["Revenue"].sum(), 2))

    print("\n--- Product-wise Sales ---")

    product_summary = merged.groupby(
        ["Product_ID", "Product_Name"], as_index=False
    ).agg(
        Total_Quantity=("Quantity_Sold", "sum"),
        Total_Revenue=("Revenue", "sum")
    )

    print(
        product_summary.sort_values(
            "Total_Quantity", ascending=False
        )
    )

    print("\n--- Category-wise Revenue ---")

    print(
        merged.groupby("Category")["Revenue"].sum().sort_values(
            ascending=False
        )
    )

    merged["Month"] = (
        merged["Sale_Date"].dt.to_period("M").astype(str)
    )

    monthly = merged.groupby(
        "Month", as_index=False
    )["Revenue"].sum()

    print("\n--- Monthly Revenue ---")
    print(monthly)

    return merged, product_summary, monthly

def show_best_selling_product(product_summary):

    best_product = product_summary.sort_values(
        "Total_Quantity", ascending=False
    ).iloc[0]

    print("\n--- Best Selling Product ---")
    print("Product Name:", best_product["Product_Name"])
    print("Quantity Sold:", best_product["Total_Quantity"])

def show_best_category(merged):

    category_sales = merged.groupby("Category")["Revenue"].sum()

    best_category = category_sales.idxmax()

    print("\n--- Best Performing Category ---")
    print("Category:", best_category)
    print("Total Revenue:", round(category_sales.max(), 2))

def show_sales_summary(merged, products_df):

    total_products = products_df["Product_ID"].nunique()

    total_quantity = merged["Quantity_Sold"].sum()

    total_revenue = merged["Revenue"].sum()

    total_transactions = merged["Sale_ID"].nunique()

    print("\n========== SALES SUMMARY REPORT ==========")
    print("Total Products:", total_products)
    print("Total Quantity Sold:", total_quantity)
    print("Total Revenue:", round(total_revenue, 2))
    print("Total Transactions:", total_transactions)
    print("==========================================")

def show_inventory_report(products_df):
    report = products_df.copy()

    report["Stock_Value"] = (
        report["Stock_Quantity"] * report["Unit_Price"]
    )

    report["Low_Stock"] = (
        report["Stock_Quantity"] <= report["Reorder_Level"]
    )

    print("\n--- Inventory Report ---")
    print(report)

    print(
        "\nTotal inventory value:",
        round(report["Stock_Value"].sum(), 2)
    )

    print("\n--- Low Stock Items ---")
    print(report[report["Low_Stock"]])

    return report


def predict_monthly_sales(monthly):
    from sklearn.linear_model import LinearRegression

    if len(monthly) < 3:
        print("At least three monthly observations are needed for this demo.")
        return None

    X = np.arange(len(monthly)).reshape(-1, 1)
    y = monthly["Revenue"].values

    model = LinearRegression()
    model.fit(X, y)

    next_month = np.array([[len(monthly)]])

    prediction = model.predict(next_month)[0]

    print(
        "\nIllustrative next-month revenue estimate:",
        round(prediction, 2)
    )

    return prediction
