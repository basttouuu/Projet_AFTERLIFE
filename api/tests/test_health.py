from app import db
from app.core.config import Settings


def test_health_ok(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "database": "ok"}


def test_health_database_down(client, monkeypatch):
    monkeypatch.setattr(db, "database_is_up", lambda: False)
    response = client.get("/health")
    assert response.status_code == 503
    assert response.json()["database"] == "unreachable"


def test_scalingo_database_url_is_converted():
    settings = Settings(database_url="postgres://user:pw@host:5432/base")
    assert settings.database_url == "postgresql+psycopg://user:pw@host:5432/base"


def test_cors_origins_are_split():
    settings = Settings(database_url="sqlite://", cors_origins="https://a.fr, https://b.fr")
    assert settings.cors_origin_list == ["https://a.fr", "https://b.fr"]
