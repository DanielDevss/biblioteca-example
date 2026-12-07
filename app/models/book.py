from datetime import date
from app.database.base import Base

from sqlalchemy import String, ForeignKey, Integer, Date
from sqlalchemy.orm import Mapped, mapped_column, relationship

class Book(Base):
    __tablename__ = "books"
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    author_id: Mapped[int] = mapped_column(ForeignKey("authors.id"),nullable=False)
    title: Mapped[str] = mapped_column(String(100), nullable=False)
    isbn: Mapped[str] = mapped_column(String(13), nullable=False, unique=True)
    published_at: Mapped[date|None] = mapped_column(Date, nullable=True)
    
    author: Mapped["Author"] = relationship(back_populates="books")
    detail: Mapped["BookDetail | None"] = relationship(back_populates="books", uselist=False)
    categories: Mapped[list["Category"]] = relationship(secondary="book_categories", back_populates="books")