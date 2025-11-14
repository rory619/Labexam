from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship
from sqlalchemy import String, Integer, ForeignKey, UniqueConstraint

class Base(DeclarativeBase):
    pass

class AuthorDB(Base):
    __tablename__ = "authors"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]=mapped_column(String(100), nullable=False)
    email: Mapped[str]=mapped_column(String(100), nullable=False)
    year_started:[int]=mapped_column(Integer, nullable = False)
    book_id:Mapped[list["ProjectDB"]] = relationship(back_populates="owner", cascade = "all, delete_orphan")


class BookDB(Base):
    __tablename__ = "books"
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[int]=mapped_column(Integer, nullable =  False)
    pages: Mapped[int]=mapped_column(Integer, nullable = False)
    book_id:Mapped[list["ProjectDB"]] = relationship(back_populates="owner", cascade = "all, delete_orphan")

 id: primary key= True
 title:int (unique=True)
 pages:int (unique=True)
 book_id:int (nullable=False)


