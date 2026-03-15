"""
FastAPI application entry point.

Defines the REST API routes for managing products, including CRUD operations.
All route handlers are async to enable non-blocking I/O with the database.
"""

from contextlib import asynccontextmanager
from fastapi import FastAPI, Depends
from models import Products
from database import session, engine
import database_models
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

random_products = [
    Products(
        id=1,
        name="Laptop",
        description="High performance laptop",
        quantity=10,
        price=1200.0,
    ),
    Products(
        id=2,
        name="Smartphone",
        description="Latest model smartphone",
        quantity=25,
        price=799.99,
    ),
    Products(
        id=3,
        name="Headphones",
        description="Noise-cancelling headphones",
        quantity=40,
        price=199.5,
    ),
    Products(
        id=4,
        name="Keyboard",
        description="Mechanical keyboard",
        quantity=30,
        price=89.99,
    ),
]

async def init_db():
    """
    Seed the database with initial product data.

    Checks whether the products table is empty and, if so, inserts
    the predefined ``random_products`` list into the database.
    Creates all tables from the ORM metadata before seeding.
    """
    async with engine.begin() as conn:
        await conn.run_sync(database_models.Base.metadata.create_all)

    async with session() as db:
        result = await db.execute(select(database_models.Products))
        if not result.scalars().all():
            for product in random_products:
                db.add(database_models.Products(**product.model_dump()))
            await db.commit()


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Manage application startup and shutdown lifecycle.

    Runs ``init_db`` on startup to ensure tables exist and sample data
    is present before the first request is handled.

    Args:
        app (FastAPI): The FastAPI application instance.
    """
    await init_db()
    yield


app = FastAPI(lifespan=lifespan)


async def get_db():
    """
    Provide an async database session for dependency injection.

    Yields:
        AsyncSession: An active SQLAlchemy async database session.

    Note:
        The session is automatically closed after the request completes.
    """
    async with session() as db:
        yield db

@app.get("/")
async def greet():
    """
    Health-check endpoint.

    Returns:
        str: A greeting message confirming the API is running.
    """
    return "Hello World!"

@app.get("/products")
async def getProducts(db: AsyncSession = Depends(get_db)):
    """
    Retrieve all products from the database.

    Args:
        db (AsyncSession): Async database session injected via dependency.

    Returns:
        list[Products]: A list of all product records.
    """
    result = await db.execute(select(database_models.Products))
    return result.scalars().all()

@app.get("/products/{id}")
async def getProductsById(id: int, db: AsyncSession = Depends(get_db)):
    """
    Retrieve a single product by its ID.

    Args:
        id (int): The unique identifier of the product.
        db (AsyncSession): Async database session injected via dependency.

    Returns:
        Products: The product record if found.
        str: A not-found message if no product with the given ID exists.
    """
    result = await db.execute(select(database_models.Products).filter(database_models.Products.id == id))
    db_product = result.scalars().first()

    if db_product:
        return db_product

    return "Product not found!"

@app.post("/products")
async def createProducts(product: Products, db: AsyncSession = Depends(get_db)):
    """
    Create a new product in the database.

    Args:
        product (Products): The product data to be persisted.
        db (AsyncSession): Async database session injected via dependency.

    Returns:
        Products: The newly created product data.
    """
    db.add(database_models.Products(**product.model_dump()))
    await db.commit()
    return product

@app.put("/products")
async def updateProducts(id: int, product: Products, db: AsyncSession = Depends(get_db)):
    """
    Update an existing product by its ID.

    Args:
        id (int): The unique identifier of the product to update.
        product (Products): The updated product data.
        db (AsyncSession): Async database session injected via dependency.

    Returns:
        str: A success message if the product was updated.
        str: A not-found message if no product with the given ID exists.
    """
    result = await db.execute(select(database_models.Products).filter(database_models.Products.id == id))
    db_product = result.scalars().first()

    if db_product:
        db_product.description = product.description
        db_product.name = product.name
        db_product.price = product.price
        db_product.quantity = product.quantity
        await db.commit()
        return "Product updated successfully!"

    return "Product not found!"

@app.delete("/products")
async def deleteProducts(id: int, db: AsyncSession = Depends(get_db)):
    """
    Delete a product by its ID.

    Args:
        id (int): The unique identifier of the product to delete.
        db (AsyncSession): Async database session injected via dependency.

    Returns:
        str: A success message if the product was deleted.
        str: A not-found message if no product with the given ID exists.
    """
    result = await db.execute(select(database_models.Products).filter(database_models.Products.id == id))
    db_product = result.scalars().first()

    if db_product:
        await db.delete(db_product)
        await db.commit()
        return "Product deleted successfully!"

    return "Product not found!"