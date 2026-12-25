"""Initialize a new database from the ORM schema; never replace existing records."""
import os

from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session

from database import db_url
from database_model import Base, Product


def initialize(url=None, seed=False):
    engine = create_engine(url or os.getenv('DATABASE_URL_UNPOOLED') or db_url, pool_pre_ping=True)
    Base.metadata.create_all(engine)
    with Session(engine) as db:
        if seed and db.scalar(select(Product.id).limit(1)) is None:
            db.add_all([
                Product(id=1, name='Laptop', price=999.99, quantity=10, description='Demo high-performance laptop'),
                Product(id=2, name='Smartphone', price=499.99, quantity=25, description='Demo smartphone'),
                Product(id=3, name='Headphones', price=199.99, quantity=15, description='Demo noise-cancelling headphones')])
            db.commit()
    engine.dispose()


if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument('--seed', action='store_true', help='Add three demo products only when the table is empty')
    args = parser.parse_args()
    initialize(seed=args.seed)
    print('Product schema is ready.')
