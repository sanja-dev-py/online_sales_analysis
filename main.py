from product import Product
from product_manager import ProductManager

manager = ProductManager()
manager.add_product(Product("Gaming laptop", 1200.0, 8))
manager.add_product(Product("Miš", 25.5, 40))
manager.add_product(Product("Tastatura", 60.0, 20))
manager.add_product(Product("Monitor", 300.0, 10))

