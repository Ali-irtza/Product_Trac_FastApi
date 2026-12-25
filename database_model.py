from sqlalchemy import CheckConstraint, Column, Float, Integer, String
from sqlalchemy.orm import declarative_base

Base = declarative_base()


class Product(Base):
    __tablename__ = 'product'
    __table_args__ = (CheckConstraint('price >= 0', name='product_nonnegative_price'),
                      CheckConstraint('quantity >= 0', name='product_nonnegative_quantity'))
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(200), nullable=False)
    price = Column(Float, nullable=False)
    quantity = Column(Integer, nullable=False)
    description = Column(String(2000), nullable=False)
