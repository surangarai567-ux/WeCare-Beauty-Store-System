from read import read_products
from write import save_products, make_invoice
from operation import process_sale, restock

def show_menu():
    """
    Display the main menu options to the user.
    """
    print("\n==== WeCare Skin ====")
    print("1. Show Products")
    print("2. Sale")
    print("3. Restock")
    print("4. Exit")
    print("======================")

def show_products(products):
    """
    Display the list of available products with name, price, and stock quantity.

    Args:
        products (list): List of product dictionaries.
    """
    print("\n==== Products ====")
    i = 1  # Starting counting from 1
    for p in products:
        print(f"{i}. {p['name']} - Rs.{p['price']} (Stock: {p['qty']}) , Origin :{p['origin']}")
        i += 1 

def main():
    """
    Main function to run the WeCare Skin management system.
    Handles product viewing, sales processing, and restocking.
    """
    products = read_products()  # Loading products from file

    while True:
        show_menu()
        choice = input("Enter choice (1-4): ")

        if choice == '1':
            # Showing product list
            show_products(products)

        elif choice == '2':
            # Processing a sale
            show_products(products)
            try:
                p_num = int(input("Enter product number: "))
                if not 1 <= p_num <= len(products):
                    print("Invalid product number!")
                    continue

                qty = int(input("Enter quantity: "))
                if qty <= 0:
                    print("Quantity must be positive!")
                    continue

                # Retrieving selected product
                product = products[p_num - 1]
                free_items = qty // 3  # "Buy 3 Get 1 Free" logic
                total_qty = qty + free_items

                # Checking stock availability
                if product['qty'] < total_qty:
                    print(f"Not enough stock! Available: {product['qty']}")
                    continue

                # Calculating total price and update stock
                total = qty * product['price']
                product['qty'] -= total_qty

                # Inputing customer name
                customer = input("Customer name: ") or "Customer"

                # Generating invoice
                make_invoice(customer, [{
                    'name': product['name'],
                    'brand': product['brand'],
                    'qty': qty,
                    'price': total
                }], total)

                # Saving updated product list
                save_products(products)
                print(f"Sold! Total = Rs{total} (Free items = {free_items})")

            except ValueError:
                print("Please enter valid numbers!")

        elif choice == '3':
            # Restocking a product
            show_products(products)
            try:
                p_num = int(input("Enter product number: "))
                if not 1 <= p_num <= len(products):
                    print("Invalid product number!")
                    continue

                qty = int(input("Enter quantity to add: "))
                if qty <= 0:
                    print("Quantity must be positive!")
                    continue

                # Optional: updating cost price
                new_cost = input("New cost (leave blank to keep current): ")
                if new_cost:
                    try:
                        new_cost = float(new_cost)
                        restock(products, p_num - 1, qty, new_cost)
                    except:
                        print("Invalid price!")
                        continue
                else:
                    restock(products, p_num - 1, qty)

                save_products(products)
                print(f"Restocked! New quantity = {products[p_num - 1]['qty']}")

            except ValueError:
                print("Please enter numbers only!")

        elif choice == '4':
            # Exiting the program
            print("Thank you!")
            break

        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()
