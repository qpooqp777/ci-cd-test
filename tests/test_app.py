"""Tests for the web application."""

import pytest
from app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


def test_health(client):
    resp = client.get("/health")
    assert resp.status_code == 200
    data = resp.get_json()
    assert data["status"] == "healthy"


def test_index(client):
    resp = client.get("/")
    assert resp.status_code == 200
    data = resp.get_json()
    assert "message" in data


def test_greet(client):
    resp = client.get("/api/greet/DevOps")
    assert resp.status_code == 200
    data = resp.get_json()
    assert data["greeting"] == "Hello, DevOps!"
