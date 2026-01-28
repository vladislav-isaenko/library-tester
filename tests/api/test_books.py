import requests
from app.models import Book

def test_create_book(base_url):
    response = requests.post(
        f"{base_url}/books",
        params={"title": "Test Book", "author": "Tester"}
    )

    assert response.status_code == 200
    body = response.json()
    assert body["title"] == "Test Book"
    assert body["author"] == "Tester"


def test_get_books(base_url):
    response = requests.get(f"{base_url}/books")

    assert response.status_code == 200
    assert isinstance(response.json(), list)
    assert len(response.json()) > 0


def test_create_book_success(create_book):
    book = create_book("Clean Code", "Robert Martin")

    assert book["title"] == "Clean Code"
    assert book["author"] == "Robert Martin"


def test_get_books_returns_list(base_url):
    response = requests.get(f"{base_url}/books")

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_create_book_without_title(base_url):
    response = requests.post(
        f"{base_url}/books",
        params={"author": "Someone"}
    )

    assert response.status_code == 422


def test_create_book_without_author(base_url):
    response = requests.post(
        f"{base_url}/books",
        params={"title": "No Author"}
    )

    assert response.status_code == 422


def test_book_saved_in_db(create_book, db_session):
    created = create_book("DB Test", "SQL Guy")

    book = db_session.query(Book).filter_by(id=created["id"]).first()

    assert book is not None
    assert book.title == "DB Test"
