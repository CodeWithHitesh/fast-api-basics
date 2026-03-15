"""
Pydantic schema models module.

Defines request/response models used for data validation and serialisation.
"""

from pydantic import BaseModel

class Products(BaseModel):
    """
    Pydantic schema for product data validation.

    Attributes:
        id (int): Unique identifier for the product.
        name (str): Name of the product.
        description (str): Detailed description of the product.
        quantity (int): Available stock quantity of the product.
        price (float): Price of the product.
    """

    id: int
    name: str
    description: str
    quantity: int
    price: float