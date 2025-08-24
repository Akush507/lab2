products = {}

def add_product(name, price):
    if name in products:
        print(f"{name} already exists with price {products[name]}")
    else:
        products[name] = price
        print(f"Added {name} with price {price}")

def update_price(name, price):
    if name in products:
        products[name] = price
        print(f"Updated {name} price to {price}")
    else:
        print(f"{name} not found. Use add_product to add it first.")

# Example usage
add_product("Laptop", 1200)
add_product("Phone", 800)
update_price("Laptop", 1100)
update_price("Tablet", 600)

print("Current products:", products)
