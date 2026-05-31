from datetime import datetime

def save_products(products):
    """
    Save the list of products to the 'products.txt' file.

    Args:
        products (list): A list of product dictionaries. Each dictionary should contain:
            - 'name' (str): Product name
            - 'brand' (str): Product brand
            - 'qty' (int): Quantity in stock
            - 'cost' (float): Cost price of the product
            - 'origin' (str): Country of origin

    This function overwrites the file with updated product data.
    """
    with open('products.txt', 'w') as f:
        for p in products:
            # Writing each product as a comma-separated line
            f.write(f"{p['name']},{p['brand']},{p['qty']},{p['cost']},{p['origin']}\n")


def make_invoice(customer, items, total):
    """
    Generate and save a purchase invoice for a customer.

    Args:
        customer (str): Name of the customer.
        items (list): A list of dictionaries, each representing a purchased item with:
            - 'name' (str): Product name
            - 'brand' (str): Product brand
            - 'qty' (int): Quantity bought (excluding free items)
            - 'price' (float): Total price for that product
        total (float): The grand total amount for the purchase.

    Returns:
        str: The filename of the generated invoice.

    This function creates a timestamped invoice file with all purchase details.
    """
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"invoice_{timestamp}.txt"
    
    with open(filename, 'w') as f:
        f.write("=== WECARE SKIN ===\n")
        f.write(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"Customer: {customer}\n\n")
        f.write("ITEMS PURCHASED:\n")
        f.write("-" * 50 + "\n")
        
        for item in items:
            # Writing product details including free quantity
            f.write(f"{item['name']} ({item['brand']})\n")
            f.write(f"Quantity: {item['qty']} (Free = {item['qty']//3})\n")
            f.write(f"Price: Rs.{item['price']:.2f}\n")
            f.write("-" * 50 + "\n")

        f.write(f"\nTOTAL AMOUNT = Rs.{total:.2f}\n")
        f.write("\nThank you for your purchase!\n")
    
    return filename
