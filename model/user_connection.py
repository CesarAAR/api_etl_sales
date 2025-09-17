from config.db import SessionLocal
from model.models import Ventas
from sqlalchemy.orm import Session
from typing import List, Optional
from sqlalchemy import asc,desc

class UserConnection:
    def __init__(self):
        self.session: Session = SessionLocal()

    def close(self):
        self.session.close()

    def bulk_insert(self, data: List[dict]):
        try:
            self.session.bulk_insert_mappings(Ventas, data)
            self.session.commit()
        except Exception as e:
            self.session.rollback()
            raise e
        
    def get_paginated(self, skip: int = 0, limit: int = 100):
        return self.session.query(Ventas).offset(skip).limit(limit).all()
    
    def get_by_date(
        self, 
        year: Optional[int] = None, 
        month: Optional[int] = None, 
        day: Optional[int] = None
    ) -> List[Ventas]:
        query = self.session.query(Ventas)
        if year:
            from sqlalchemy import extract
            query = query.filter(extract("year", Ventas.order_date) == year)
        if month:
            from sqlalchemy import extract
            query = query.filter(extract("month", Ventas.order_date) == month)
        if day:
            from sqlalchemy import extract
            query = query.filter(extract("day", Ventas.order_date) == day)
        return query.all()

    def delete_all(self):
        try:
            self.session.query(Ventas).delete()
            self.session.commit()
        except Exception as e:
            self.session.rollback()
            raise e
    
    def negative_profit(self):
        return self.session.query(Ventas).order_by(asc(Ventas.profit)).first()
    
    def positive_profit(self):
        return self.session.query(Ventas).order_by(desc(Ventas.profit)).first()