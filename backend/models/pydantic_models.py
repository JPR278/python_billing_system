from pydantic import BaseModel 

class ProductCreate(BaseModel):
    name:str 
    price:float


class BillCreate(BaseModel):
    total:float