
import pandas as pd
from product import Product

PRODUCT_PATH = "data/products.csv"


class Inventory:
    def __init__(self):
        self.products = []

    def load_products(self):
        df = pd.read_csv(PRODUCT_PATH)

        print("\n--- Data Cleaning: Products ---")

        original_count = len(df)

        # Step 1: Remove extra spaces from text columns
        text_columns = ["Product_ID", "Product_Name", "Category"]

        for col in text_columns:
            df[col] = df[col].astype("string").str.strip()
            df[col] = df[col].replace("", pd.NA)

        # Step 2: Convert numeric columns into proper numeric format
        numeric_columns = [
            "Unit_Price", "Stock_Quantity", "Reorder_Level"
        ]

        for col in numeric_columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")

        # Step 3: Remove rows containing missing values
        missing_count = df.isnull().any(axis=1).sum()
        df = df.dropna()

        # Step 4: Remove duplicate Product IDs
        duplicate_count = df.duplicated(
            subset=["Product_ID"]
        ).sum()

        df = df.drop_duplicates(
            subset=["Product_ID"],
            keep="first"
        )

        # Step 5: Remove invalid negative values
        invalid_mask = (
            (df["Unit_Price"] < 0) |
            (df["Stock_Quantity"] < 0) |
            (df["Reorder_Level"] < 0)
        )

        invalid_count = invalid_mask.sum()
        df = df[~invalid_mask].copy()

        # Step 6: Set correct data types
        df["Unit_Price"] = df["Unit_Price"].astype(float)
        df["Stock_Quantity"] = df["Stock_Quantity"].astype(int)
        df["Reorder_Level"] = df["Reorder_Level"].astype(int)

        cleaned_count = len(df)

        print("Original Records:", original_count)
        print("Missing Records Removed:", missing_count)
        print("Duplicate Records Removed:", duplicate_count)
        print("Invalid Records Removed:", invalid_count)
        print("Cleaned Records:", cleaned_count)

        # Create Product objects using cleaned data
        self.products = [
            Product(
                row.Product_ID, row.Product_Name, row.Category,
                row.Unit_Price, row.Stock_Quantity, row.Reorder_Level
            )
            for row in df.itertuples(index=False)
        ]

        return df

    def display_products(self):
        print("\n--- Current Inventory ---")
        for product in self.products:
            product.display()

    def low_stock_products(self):
        print("\n--- Low Stock Products ---")
        low_items = [p for p in self.products if p.is_low_stock()]

        for product in low_items:
            product.display()

        return low_items
    def search_product(self, product_id):
        for product in self.products:
            if product.product_id == product_id:
                print("\n--- Product Found ---")
                product.display()
                return product

        print("\nProduct Not Found!")
        return None
    def update_stock(self, product_id, quantity):
        for product in self.products:
            if product.product_id == product_id:
                product.stock_quantity += quantity
                print("\nStock Updated Successfully!")
                print("New Stock:", product.stock_quantity)
                return

        print("\nProduct Not Found!")
