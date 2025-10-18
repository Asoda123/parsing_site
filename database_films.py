from sqlalchemy import Table, Column, create_engine, String, ForeignKey, nulls_last
from sqlalchemy.orm import DeclarativeBase , sessionmaker, Mapped, mapped_column, relationship

engine = create_engine("sqlite:///series.db", echo=True)
Session = sessionmaker(bind=engine)

class Base(DeclarativeBase):
    def create_db(self):
        Base.metadata.create_all(engine)
    def drop_db(self):
        Base.metadata.drop_all(engine)

class Series(Base):
    __tablename__ = 'series'
    id : Mapped[int] = mapped_column(primary_key=True)
    name : Mapped[str] = mapped_column(String(90))
    rating: Mapped[str] = mapped_column(String(100), nullable=True)
    url : Mapped[str] = mapped_column(String(90))
    img : Mapped[str] = mapped_column(String(500))

#
#
base = Base()
base.create_db()
# base.drop_db()