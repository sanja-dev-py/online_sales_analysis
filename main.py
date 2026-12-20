import random
from product import Product
from product_manager import ProductManager
from cart import Cart

manager = ProductManager()
manager.add_product(Product("Gaming laptop", 1200.0, 8))
manager.add_product(Product("Miš", 25.5, 40))
manager.add_product(Product("Tastatura", 60.0, 20))
manager.add_product(Product("Monitor", 300.0, 10))


cart = Cart()
for product in random.sample(manager.products, 3):
    cart.add_product(product)

cart.display_cart()
print(f"Ukupno za naplatu: {cart.total()}")

