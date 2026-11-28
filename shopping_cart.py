from dataclasses import dataclass


class OutOfStockError(Exception):
    pass


class Product:
    def __init__(self, product_id, name, price, stock):
        self.id = product_id
        self.name = name
        self.price = price
        self.stock = stock


class Customer:
    def __init__(self, customer_id, name):
        self.id = customer_id
        self.name = name


@dataclass
class CartItem:
    product: Product
    quantity: int


class PricingEngine:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def calculate_total(self, items):
        subtotal = sum(item.product.price * item.quantity for item in items)
        discount = subtotal * 0.10 if subtotal >= 50000 else 0
        return subtotal, discount, subtotal - discount


class ShoppingCart:
    def __init__(self, customer):
        self.customer = customer
        self.items = []

    def add_product(self, product, quantity):
        if quantity <= 0:
            raise ValueError("Quantity must be greater than zero.")
        if quantity > product.stock:
            raise OutOfStockError(f"Only {product.stock} units of {product.name} available.")
        product.stock -= quantity
        for item in self.items:
            if item.product.id == product.id:
                item.quantity += quantity
                break
        else:
            self.items.append(CartItem(product, quantity))
        print(f"Added {quantity} x {product.name} to cart.")

    def remove_product(self, product_id):
        for item in self.items:
            if item.product.id == product_id:
                item.product.stock += item.quantity
                self.items.remove(item)
                print(f"Removed {item.product.name} from cart.")
                return
        print("Product not found in cart.")

    def show_cart(self):
        if not self.items:
            print("Your cart is empty.")
            return
        print(f"\n--- {self.customer.name}'s Cart ---")
        for item in self.items:
            print(f"{item.product.name} x {item.quantity} = Rs. {item.product.price * item.quantity:.2f}")
        subtotal, discount, total = PricingEngine().calculate_total(self.items)
        print(f"Subtotal: Rs. {subtotal:.2f}")
        print(f"Discount: Rs. {discount:.2f}")
        print(f"Total: Rs. {total:.2f}")

    def checkout(self):
        if not self.items:
            print("Cart is empty. Add products first.")
            return
        self.show_cart()
        print("Order placed successfully!")
        self.items.clear()


def read_integer(prompt):
    try:
        return int(input(prompt))
    except ValueError:
        print("Please enter a valid whole number.")
        return None


def main():
    products = {
        101: Product(101, "Laptop", 50000, 5),
        102: Product(102, "Mouse", 500, 10),
        103: Product(103, "Phone", 20000, 3),
        104: Product(104, "Keyboard", 1500, 8),
    }
    name = input("Enter customer name: ").strip() or "Guest"
    customer = Customer(1, name)
    cart = ShoppingCart(customer)

    while True:
        print("\n===== ONLINE SHOPPING CART =====")
        print("1. View Products")
        print("2. Add Product")
        print("3. View Cart")
        print("4. Remove Product")
        print("5. Checkout")
        print("6. Exit")
        choice = input("Enter choice (1-6): ").strip()

        if choice == "1":
            print("\nID | Product | Price | Stock")
            for p in products.values():
                print(f"{p.id} | {p.name} | Rs. {p.price:.2f} | {p.stock}")
        elif choice == "2":
            product_id = read_integer("Enter product ID: ")
            if product_id is None:
                continue
            product = products.get(product_id)
            if product is None:
                print("Invalid product ID.")
                continue
            quantity = read_integer("Enter quantity: ")
            if quantity is None:
                continue
            try:
                cart.add_product(product, quantity)
            except (OutOfStockError, ValueError) as error:
                print(f"Error: {error}")
        elif choice == "3":
            cart.show_cart()
        elif choice == "4":
            product_id = read_integer("Enter product ID to remove: ")
            if product_id is not None:
                cart.remove_product(product_id)
        elif choice == "5":
            cart.checkout()
        elif choice == "6":
            print("Thank you for shopping!")
            break
        else:
            print("Invalid choice. Select 1 to 6.")


if __name__ == "__main__":
    main()
