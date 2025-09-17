from sqlalchemy import Column, Integer, String, Date, Float
from config.db import Base


class Ventas(Base):
    __tablename__ = "ventas"

    id = Column(Integer, primary_key=True, autoincrement=True)
    order_id = Column(String, nullable=True)
    order_date = Column(Date)
    ship_date = Column(Date)
    product_id = Column(String, nullable=True)
    product_name = Column(String, nullable=True)
    sales = Column(Float)
    quantity = Column(Integer)
    discount = Column(Float)
    profit  = Column(Float)
