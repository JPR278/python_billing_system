from services.data import add_product , get_product , new_bill , get_bill
from models.pydantic_models import ProductCreate , BillCreate
from fastapi import APIRouter , Depends
from sqlalchemy.orm  import Session 
from database.deps import get_db

router = APIRouter()

@router.post("/addproduct")
def ADD_product(data:ProductCreate , db:Session = Depends (get_db)):
    return add_product (data,db)

@router.get("/products")
def Get_product(db:Session = Depends(get_db)):
    return get_product (db)

@router.post("/newbill")
def New_bill(data:BillCreate , db:Session = Depends(get_db)):
    return new_bill(data,db)

@router.get("/getbills")
def Get_bill(db:Session = Depends(get_db)):
    return get_bill(db)