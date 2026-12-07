from app.database.base import Base

from sqlalchemy import String, ForeignKey, Text, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship

class BookDetail(Base):
    __tablename__ = "book_details"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    book_id: Mapped[int] = mapped_column(ForeignKey("books.id"), nullable=False, unique=True)
    synopsis: Mapped[str|None] = mapped_column(Text, nullable=True)
    pages: Mapped[int|None] = mapped_column(Integer, nullable=True)
    language: Mapped[str|None] = mapped_column(String(50), nullable=True)
    
    book: Mapped["Book"] = relationship(back_populates="detail")
    
    