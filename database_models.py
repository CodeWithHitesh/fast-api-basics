"""
Database ORM models module.

Defines SQLAlchemy ORM models that map to database tables.
"""

from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import Integer, String, Column, Float

Base = declarative_base()

class Products(Base):
    """
    ORM model representing a product in the database.

    Attributes:
        id (int): Primary key and unique identifier for the product.
        name (str): Name of the product.
        description (str): Detailed description of the product.
        quantity (int): Available stock quantity of the product.
        price (float): Price of the product.
    """

    __tablename__ = "product"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String) 
    description = Column(String)
    quantity = Column(Integer)
    price = Column(Float)