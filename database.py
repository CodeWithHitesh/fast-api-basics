"""
Database configuration module.

Sets up the async SQLAlchemy engine and session factory for PostgreSQL
using the asyncpg driver, enabling fully non-blocking database I/O.
"""

from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker

db_url = "postgresql+asyncpg://postgres:admin@localhost:5432/hitesh"
engine = create_async_engine(url=db_url)
session = async_sessionmaker(bind=engine, autoflush=False, autocommit=False, class_=AsyncSession)