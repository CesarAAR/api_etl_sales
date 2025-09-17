from pydantic import BaseModel
from datetime import date

class VentasSchema(BaseModel):
    id: int
    order_id: str
    order_date: date
    ship_date: date
    product_id: str
    product_name: str
    sales: float
    quantity: int
    discount: float
    profit: float