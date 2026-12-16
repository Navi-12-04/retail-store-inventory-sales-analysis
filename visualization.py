
import matplotlib.pyplot as plt


def plot_inventory(products_df):
    top_products = products_df.nlargest(
        20, "Stock_Quantity"
    ).sort_values("Stock_Quantity")

    plt.figure(figsize=(12, 7))

    plt.barh(
        top_products["Product_Name"],
        top_products["Stock_Quantity"]
    )

    plt.title("Top 20 Products by Current Stock")
    plt.xlabel("Units in Stock")
    plt.ylabel("Product Name")

    plt.tight_layout()
    plt.show()


def plot_product_sales(product_summary):
    top_products = product_summary.nlargest(
        20, "Total_Quantity"
    ).sort_values("Total_Quantity")

    plt.figure(figsize=(12, 7))

    plt.barh(
        top_products["Product_Name"],
        top_products["Total_Quantity"]
    )

    plt.title("Top 20 Products by Quantity Sold")
    plt.xlabel("Quantity Sold")
    plt.ylabel("Product Name")

    plt.tight_layout()
    plt.show()


def plot_monthly_revenue(monthly):
    plt.figure(figsize=(10, 5))

    plt.plot(
        monthly["Month"],
        monthly["Revenue"],
        marker="o"
    )

    plt.title("Monthly Sales Revenue")
    plt.xlabel("Month")
    plt.ylabel("Revenue")

    plt.xticks(rotation=30)
    plt.tight_layout()
    plt.show()
