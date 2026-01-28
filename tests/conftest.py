import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import pytest
import requests
from app.db import SessionLocal

BASE_URL = "http://127.0.0.1:8000"

@pytest.fixture(scope="session")
def base_url():
    return BASE_URL


@pytest.fixture
def create_book(base_url):
    def _create(title="Default Book", author="Tester"):
        response = requests.post(
            f"{base_url}/books",
            params={"title": title, "author": author}
        )
        assert response.status_code == 200
        return response.json()

    return _create


@pytest.fixture
def db_session():
    db = SessionLocal()
    yield db
    db.close()
