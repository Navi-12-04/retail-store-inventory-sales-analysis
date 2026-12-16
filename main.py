
from inventory import Inventory
from analysis import (
    load_sales, create_sales_analysis, show_inventory_report,
    predict_monthly_sales, show_best_selling_product,
    show_best_category, show_sales_summary
)
from visualization import (
    plot_inventory, plot_product_sales, plot_monthly_revenue
)


def main():

    print("PROJECT 6: RETAIL STORE INVENTORY AND SALES ANALYSIS SYSTEM")

    inventory = Inventory()
    products_df = inventory.load_products()

    sales_data = None

    while True:

        print("\n===== MAIN MENU =====")
        print("1. Search Product")
        print("2. Update Stock")
        print("3. View Low Stock Products")
        print("4. Inventory Report")
        print("5. Sales Analysis")
        print("6. Best Selling Product")
        print("7. Best Performing Category")
        print("8. Sales Summary")
        print("9. Show Graphs")
        print("10. Sales Prediction")
        print("11. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":

            search_id = input("Enter Product ID: ")
            inventory.search_product(search_id)

        elif choice == "2":

            product_id = input("Enter Product ID: ")

            try:
                quantity = int(input("Enter quantity to add: "))
                inventory.update_stock(product_id, quantity)
            except ValueError:
                print("Please enter a valid number!")

        elif choice == "3":

            inventory.low_stock_products()

        elif choice == "4":

            show_inventory_report(products_df)

        elif choice in ["5", "6", "7", "8", "9", "10"]:

            if sales_data is None:
                sales_df = load_sales()
                sales_data = create_sales_analysis(
                    products_df, sales_df
                )

            merged, product_summary, monthly = sales_data

            if choice == "5":
                print("\n--- Sales Analysis Completed ---")

            elif choice == "6":
                show_best_selling_product(product_summary)

            elif choice == "7":
                show_best_category(merged)

            elif choice == "8":
                show_sales_summary(merged, products_df)

            elif choice == "9":
                plot_inventory(products_df)
                plot_product_sales(product_summary)
                plot_monthly_revenue(monthly)

            elif choice == "10":
                predict_monthly_sales(monthly)

        elif choice == "11":

            print("Thank you for using the system!")
            break

        else:
            print("Invalid choice! Please select 1 to 11.")


if __name__ == "__main__":
    main()
