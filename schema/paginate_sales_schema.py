from pydantic import BaseModel
from typing import List
from schema.sales_schema import VentasSchema

class PaginatedSales(BaseModel):
    status: int
    skip: int
    limit: int
    sales: List[VentasSchema]