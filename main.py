"""Product Trac API. Schema initialization is an explicit deployment step."""
import os

from fastapi import Depends, FastAPI, HTTPException, Path, Response
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import select, text
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from sqlalchemy.orm import Session

import database_model
from database import get_db
from models import Product

app = FastAPI(title='Product Trac API', version='1.0.0')
origins = [value.strip() for value in os.getenv('CORS_ORIGINS', 'http://localhost:3000,http://127.0.0.1:3000').split(',') if value.strip()]
app.add_middleware(CORSMiddleware, allow_origins=origins, allow_credentials=False,
                   allow_methods=['GET', 'POST', 'PUT', 'DELETE'], allow_headers=['Content-Type'])


@app.get('/')
def greet():
    return {'name': 'Product Trac API', 'docs': '/docs'}


@app.get('/health')
def health():
    return {'status': 'ok'}


@app.get('/ready')
def ready(db: Session = Depends(get_db)):
    try:
        db.execute(text('SELECT 1 FROM product LIMIT 1'))
    except SQLAlchemyError:
        raise HTTPException(503, 'Database is temporarily unavailable.') from None
    return {'status': 'ready'}


def find_product(id, db):
    product = db.get(database_model.Product, id)
    if product is None:
        raise HTTPException(404, 'Product not found.')
    return product


def save(db):
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(409, 'A product with this ID already exists or violates a data constraint.') from None


@app.get('/products', response_model=list[Product])
def get_products(db: Session = Depends(get_db)):
    return db.scalars(select(database_model.Product).order_by(database_model.Product.id)).all()


@app.get('/products/{id}', response_model=Product)
def get_product_by_id(id: int = Path(gt=0), db: Session = Depends(get_db)):
    return find_product(id, db)


@app.post('/products', response_model=Product, status_code=201)
def add_product(prod: Product, db: Session = Depends(get_db)):
    row = database_model.Product(**prod.model_dump())
    db.add(row)
    save(db)
    db.refresh(row)
    return row


@app.put('/products/{id}', response_model=Product)
def update_product(prod: Product, id: int = Path(gt=0), db: Session = Depends(get_db)):
    if prod.id != id:
        raise HTTPException(422, 'The product ID must match the URL.')
    row = find_product(id, db)
    for key, value in prod.model_dump().items():
        setattr(row, key, value)
    save(db)
    db.refresh(row)
    return row


@app.delete('/products/{id}', status_code=204)
def delete_product(id: int = Path(gt=0), db: Session = Depends(get_db)):
    db.delete(find_product(id, db))
    save(db)
    return Response(status_code=204)
