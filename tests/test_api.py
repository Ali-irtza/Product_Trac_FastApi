import os
os.environ['DATABASE_URL'] = 'sqlite://'
os.environ['CORS_ORIGINS'] = 'https://frontend.example'

from fastapi.testclient import TestClient
import pytest
from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session
from sqlalchemy.pool import StaticPool

from database import get_db
from database_model import Base, Product
from main import app


@pytest.fixture
def client():
    engine = create_engine('sqlite://', connect_args={'check_same_thread': False}, poolclass=StaticPool)
    Base.metadata.create_all(engine)
    def connection():
        with Session(engine) as db:
            yield db
    app.dependency_overrides[get_db] = connection
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()
    engine.dispose()


def product(id=50):
    return {'id': id, 'name': 'Test product', 'description': 'Synthetic test record', 'price': 12.5, 'quantity': 4}


def test_full_crud_and_persistence_across_requests(client):
    body = product()
    assert client.post('/products', json=body).status_code == 201
    assert client.get('/products/50').json() == body
    assert len(client.get('/products').json()) == 1
    updated = {**body, 'quantity': 8}
    assert client.put('/products/50', json=updated).json()['quantity'] == 8
    assert client.get('/products/50').json()['quantity'] == 8
    assert client.delete('/products/50').status_code == 204
    assert client.get('/products/50').status_code == 404


def test_duplicate_id_returns_conflict_without_breaking_subsequent_requests(client):
    assert client.post('/products', json=product()).status_code == 201
    assert client.post('/products', json=product()).status_code == 409
    assert client.post('/products', json=product(51)).status_code == 201


@pytest.mark.parametrize('change', [{'price': -1}, {'quantity': -1}, {'name': '  '}, {'id': 0}])
def test_invalid_products_are_rejected(client, change):
    assert client.post('/products', json={**product(), **change}).status_code == 422


def test_mismatched_update_cannot_change_product_id(client):
    client.post('/products', json=product())
    assert client.put('/products/50', json=product(51)).status_code == 422
    assert client.get('/products/50').status_code == 200


def test_missing_delete_is_not_reported_as_success(client):
    assert client.delete('/products/999').status_code == 404


def test_health_and_database_readiness(client):
    assert client.get('/health').json() == {'status': 'ok'}
    assert client.get('/ready').json() == {'status': 'ready'}


def test_cors_only_allows_configured_frontend(client):
    headers={'Origin': 'https://frontend.example', 'Access-Control-Request-Method': 'POST'}
    assert client.options('/products', headers=headers).headers['access-control-allow-origin'] == headers['Origin']
    headers['Origin'] = 'https://unrelated.example'
    assert 'access-control-allow-origin' not in client.options('/products', headers=headers).headers


def test_schema_initialization_is_repeatable_and_preserves_records(tmp_path):
    from init_db import initialize
    url = f"sqlite:///{tmp_path / 'test.db'}"
    initialize(url, seed=True)
    engine=create_engine(url)
    with Session(engine) as db:
        db.get(Product, 1).name = 'User edited demo'
        db.commit()
    initialize(url, seed=True)
    with Session(engine) as db:
        assert db.get(Product, 1).name == 'User edited demo'
        assert len(db.scalars(select(Product)).all()) == 3
    engine.dispose()
