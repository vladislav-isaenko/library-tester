from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from pathlib import Path

from sqlalchemy.orm import Session

from app.db import Base, engine, SessionLocal
from app.models import Book


app = FastAPI(title="Library API")

Base.metadata.create_all(bind=engine)

app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.get("/books")
def get_books():
    db: Session = SessionLocal()
    try:
        books = db.query(Book).all()
        return books
    finally:
        db.close()


@app.post("/books")
def create_book(title: str, author: str):
    db: Session = SessionLocal()
    try:
        book = Book(title=title, author=author)
        db.add(book)
        db.commit()
        db.refresh(book)
        return book
    finally:
        db.close()


@app.get("/ui", response_class=HTMLResponse)
def books_ui():
    html_path = Path("static/books.html")
    return html_path.read_text(encoding="utf-8")
