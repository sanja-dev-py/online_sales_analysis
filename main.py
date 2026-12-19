from product import Product
from product_manager import ProductManager

manager = ProductManager()
manager.add_product(Product("Laptop", 1200.0, 5))
manager.add_product(Product("Miš", 25.5, 40))
manager.add_product(Product("Tastatura", 60.0, 20))
manager.add_product(Product("Monitor", 300.0, 10))

manager.display_all()
print(f"Ukupna vrednost inventara: {manager.total_value()}")