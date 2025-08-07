class InventorySystem:
    def __init__(self):
        self.inventory = {}

    def view_inventory(self):
        if not self.inventory:
            print("Inventory is empty.")
        else:
            for product, data in self.inventory.items():
                print(f"Product: {product} | Quantity: {data[0]} | Price: {data[1]}")

    def add_product(self, product, qty, price):
        try:
            qty = int(qty)
            price = float(price)
            if qty < 0 or price < 0:
                raise ValueError("Quantity and price must be non-negative.")
            if product in self.inventory:
                self.inventory[product][0] += qty
                self.inventory[product][1] = price
                print(f"Updated '{product}' with quantity {qty} and price {price}.")
            else:
                self.inventory[product] = [qty, price]
                print(f"Added '{product}' with quantity {qty} and price {price}.")
        except ValueError as e:
            print(f"Error: {e}")

    def remove_product(self, product):
        if product in self.inventory:
            del self.inventory[product]
            print(f"Removed '{product}' from inventory.")
        else:
            print("Product not found.")

    def update_product(self, product, qty, price):
        try:
            if product not in self.inventory:
                print("Product not found.")
                return
            qty = int(qty)
            price = float(price)
            if qty < 0 or price < 0:
                raise ValueError("Quantity and price must be non-negative.")
            self.inventory[product] = [qty, price]
            print(f"Updated '{product}' with quantity {qty} and price {price}.")
        except ValueError as e:
            print(f"Error: {e}")

    def calculate_total_value(self):
        total = sum(qty * price for qty, price in self.inventory.values())
        print(f"Total inventory value: {total}")

def main():
    inv = InventorySystem()
    while True:
        print("\n--- Inventory Management ---")
        print("1. View Inventory")
        print("2. Add Product")
        print("3. Remove Product")
        print("4. Update Product")
        print("5. Calculate Total Value")
        print("6. Exit")
        choice = input("Enter choice (1-6): ")

        if choice == "1":
            inv.view_inventory()
        elif choice == "2":
            prod = input("Enter product name: ")
            qty = input("Enter quantity: ")
            price = input("Enter price: ")
            inv.add_product(prod, qty, price)
        elif choice == "3":
            prod = input("Enter product name to remove: ")
            inv.remove_product(prod)
        elif choice == "4":
            prod = input("Enter product name: ")
            qty = input("Enter new quantity: ")
            price = input("Enter new price: ")
            inv.update_product(prod, qty, price)
        elif choice == "5":
            inv.calculate_total_value()
        elif choice == "6":
            print("Exiting program.")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
