from date_schema import DateSchema
from pydantic import BaseModel
from typing import Optional

class RangeDatesSchema(BaseModel):
    initial_date: DateSchema
    final_date: Optional[DateSchema] = None