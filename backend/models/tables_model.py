from sqlalchemy import String ,Column, Integer , Float , DateTime 
from database.db import Base 
from datetime import datetime

class Product (Base):
    __tablename__ = "products"

    id = Column(Integer , primary_key=True , index = True)
    name = Column(String)
    price = Column(Float)


class Bill(Base):
    __tablename__ = "bills"

    id = Column(Integer , primary_key = True , index = True)
    total = Column(Float)
    tax= Column (Float)
    grand_total = Column(Float)
    created_at = Column(DateTime , default= datetime.utcnow)
