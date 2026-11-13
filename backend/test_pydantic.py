# from pydantic import validate_call

# @validate_call
# def calc(price: int, quantity: int):
#     return price * quantity

# print(calc(10, 2))

from pydantic import BaseModel

class Product(BaseModel):
    product_name: str 
    price: int 
    in_stock: bool = True

product = Product(product_name="Keyboard", price=1500, in_stock=False)

print(product.model_dump_json())