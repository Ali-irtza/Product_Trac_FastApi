"""Database configuration supplied at deployment time, never committed credentials."""
import os
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

load_dotenv(Path(__file__).resolve().parent / '.env', override=False)
db_url = os.getenv('DATABASE_URL', '').strip()
if not db_url:
    raise RuntimeError('Set DATABASE_URL before starting Product Trac.')
if db_url.startswith('postgres://'):
    db_url = db_url.replace('postgres://', 'postgresql://', 1)
kwargs = {'pool_pre_ping': True}
if db_url.startswith('sqlite'):
    kwargs['connect_args'] = {'check_same_thread': False}
else:
    kwargs.update(pool_size=3, max_overflow=2, pool_recycle=300, connect_args={'connect_timeout': 15})
engine = create_engine(db_url, **kwargs)
session = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def get_db():
    with session() as db:
        yield db
