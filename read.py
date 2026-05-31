def read_products():
    """
    Reads product data from 'products.txt' and returns it as a list of dictionaries.

    Each line in the text file should follow this format:
        name,brand,quantity,cost,origin

    The function performs the following steps:
    - Tries to open the products.txt file in read mode.
    - Reads each line and splits it by commas.
    - Converts each valid line into a dictionary with keys:
        'name', 'brand', 'qty', 'cost', 'origin', and 'price'.
    - Calculates the selling price by doubling the cost.
    - Handles the case where the file does not exist by returning an empty list.

    Returns:
        list of dict: A list where each dictionary represents a product.
    """
    products = []
    try:
        with open('products.txt', 'r') as f:
            for line in f:
                parts = line.strip().split(',')
                if len(parts) == 5:
                    products.append({
                        'name': parts[0],
                        'brand': parts[1],
                        'qty': int(parts[2]),
                        'cost': float(parts[3]),
                        'origin': parts[4],
                        'price': float(parts[3]) * 2
                    })
    except FileNotFoundError:
        print("Products.txt not found.")
    return products
