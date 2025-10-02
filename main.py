from fastapi import FastAPI,HTTPException,Depends
from model import Product
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
from database import session,engine
import database_model
from sqlalchemy.orm import Session
app=FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"]
)
database_model.Base.metadata.create_all(bind=engine)
@app.get("/")
def greet():
    return "This is the get request"
products=[
    Product(id=1,name="Samsung",description="New Mobile Phone",price=20000,quantity=10),
    Product(id=2,name="Airbuds 425",description="Audionic ENC Airbuds",price=3900,quantity=4),
    Product(id=3,name="Vivo v20",description="Mobile Phone",price=45000,quantity=6)

]
def get_db():
    db=session()
    try:
        yield db
    finally:
        db.close()
# The below function is used if i have to put the list data into the database.
# def init_db():
#     db=session()
#     count=db.query(database_model.Product).count
#     if count==0:
#         for product in products:
#             db.add(database_model.Product(**product.model_dump()))
#         db.commit()
# init_db()
@app.get('/products')
def get_products(db:Session=Depends(get_db)):
    db_products=db.query(database_model.Product).all()
    return db_products


@app.get('/products/{item_id}')
def get_single_product(item_id: int,db:Session=Depends(get_db)):
        db_product=db.query(database_model.Product).filter(database_model.Product.id==item_id).first()
        if db_product:
            return db_product
        raise HTTPException(status_code=404, detail="Item not found")

@app.post('/products')
def add_product(product:Product,db:Session=Depends(get_db)):
    db.add(database_model.Product(**product.model_dump()))
    db.commit()
    return product

@app.put('/products/{item_id}')
def update_product(item_id: int, product: Product,db:Session=Depends(get_db)):
    db_product=db.query(database_model.Product).filter(database_model.Product.id==item_id).first()
    if db_product:    
        db_product.name=product.name
        db_product.description=product.description
        db_product.price=product.price
        db_product.quantity=product.quantity
        db.commit()
        return HTTPException(status_code=200, detail="Item updated")
    raise HTTPException(status_code=404, detail="Item not found")

@app.delete('/products/{item_id}')
def delete_product(item_id: int,db:Session=Depends(get_db)):
    db_product=db.query(database_model.Product).filter(database_model.Product.id==item_id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
        return HTTPException(status_code=200,detail={"Product deleted successfully",db_product})
    return HTTPException(status_code=404,detail="Item not found")
        
if __name__=="__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)