from app.database.base import Base
from sqlalchemy import String, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship

class Author(Base):
    __tablename__ = "authors"
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(100),nullable=False)
    biography: Mapped[str|None] = mapped_column(String(500), nullable=True)
    
    books: Mapped[list["Book"]] = relationship(back_populates="author", cascade="all")