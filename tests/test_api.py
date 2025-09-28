import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.pool import StaticPool
from sqlalchemy.orm import sessionmaker
from app.main import app
from app.api.routes import get_db
from app.models.product import Base
from app.db.session import override_engine

@pytest.fixture(scope="function")
def client():
    engine = create_engine(
        'sqlite:///:memory:',
        future=True,
        connect_args={'check_same_thread': False},
        poolclass=StaticPool
    )
    TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    Base.metadata.create_all(bind=engine)

    # Sobreescribe el engine y SessionLocal globales de la app
    override_engine(engine)

    def override_get_db():
        db = TestingSessionLocal()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as c:
        yield c
    Base.metadata.drop_all(bind=engine)


def test_crud_flow(client):
    # Create
    payload = {
        "nombre": "PanFrancés",
        "sku": "PAN-0001",
        "categoria": "Pan",
        "precio_unitario": 1.25,
        "stock": 120,
        "disponible": True
    }
    r = client.post("/api/v1/productos/", json=payload)
    assert r.status_code == 201, r.text
    data = r.json()
    pid = data["id"]

    # List
    r = client.get("/api/v1/productos/")
    assert r.status_code == 200

    # Delete
    r = client.delete(f"/api/v1/productos/{pid}")
    assert r.status_code == 204

    # Not found after delete
    r = client.get(f"/api/v1/productos/{pid}")
    assert r.status_code == 404


def test_validations(client):
    bad = {
        "nombre": "x",
        "sku": "PAN-0001",
        "categoria": "Pan",
        "precio_unitario": 0,
        "stock": -1
    }
    r = client.post("/api/v1/productos/", json=bad)
    assert r.status_code == 422
