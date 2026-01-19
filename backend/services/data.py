from database.deps import get_db
from models.pydantic_models import ProductCreate , BillCreate
from models.tables_model import Product , Bill 
from sqlalchemy.orm import Session
def add_product(data:ProductCreate , db:Session(get_db)):
    new_product = Product(name =data.name , price=data.price )
    db.add(new_product)
    db.commit()
    db.close()
    return {"message":"product added successfully"}

def get_product(db:Session(get_db)):
    return db.query(Product).all()

def new_bill(data:BillCreate, db:Session(get_db)):
    total = data.total
    tax = total*0.05
    grand_total = total+tax 
    bill_new = Bill(total =total , tax = tax , grand_total = grand_total)
    db.add(bill_new)
    db.commit()
    db.refresh(bill_new)
    return bill_new

def get_bill(db:Session(get_db)):
    return db.query(Bill).all()