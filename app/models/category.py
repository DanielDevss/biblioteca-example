from app.database.base import Base
from sqlalchemy import Table, Column, ForeignKey, Integer, String
from sqlalchemy.orm import relationship

book_categories = Table(
    "book_categories",
    Base.metadata,
    Column("book_id", ForeignKey("books.id"), primary_key=True),
    Column("category_id", ForeignKey("categories.id"), primary_key=True)
)

class Category (Base):
    __tablename__ = "categories"

    id = Column("id", Integer, primary_key=True)
    name = Column("name", String(100), nullable=False, unique=True)
    
    books = relationship("Book", secondary=book_categories, back_populates="categories")