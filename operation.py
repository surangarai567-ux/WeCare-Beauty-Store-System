def process_sale(products, product_index, quantity):
    """
    Process the sale of a product, applying a 'Buy 3 Get 1 Free' policy.

    Args:
        products (list): List of product dictionaries.
        product_index (int): Index of the product in the list.
        quantity (int): Quantity the customer wants to buy (excluding free items).

    Returns:
        tuple: A tuple containing:
            - A dictionary with sale details (name, brand, qty, price), or None if sale fails.
            - Total price of the purchased items (float), or 0 if sale fails.
    """
    try:
        product = products[product_index]
        free_qty = quantity // 3  # Calculating free items
        total_qty = quantity + free_qty

        # Checking if enough stock is available
        if product['qty'] < total_qty:
            return None, 0

        # Deducting total items (paid + free) from stock
        product['qty'] -= total_qty
        total_price = quantity * product['price']

        return {
            'name': product['name'],
            'brand': product['brand'],
            'qty': quantity,
            'price': total_price
        }, total_price

    except:
        return None, 0


def restock(products, product_index, quantity, new_cost=None):
    """
    Restock a product in the inventory and optionally update its cost and price.

    Args:
        products (list): List of product dictionaries.
        product_index (int): Index of the product to restock.
        quantity (int): Quantity to add to the stock.
        new_cost (float, optional): New cost of the product. If provided, price is updated (price = cost * 2).

    Returns:
        bool: True if restock was successful, False otherwise.
    """
    try:
        product = products[product_index]
        product['qty'] += quantity  # Increasing the quantity

        if new_cost:
            product['cost'] = new_cost
            product['price'] = new_cost * 2  # Updating price based on new cost

        return True
    except:
        return False

