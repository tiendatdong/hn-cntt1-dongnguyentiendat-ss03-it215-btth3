from fastapi import FastAPI
from typing import List, Dict

app = FastAPI()

books = [
    {"id": 1, "title": "Python 101", "author": "John Doe", "category": "programming", "year": 2020, "is_available": True},
    {"id": 2, "title": "Web Development", "author": "Jane Smith", "category": "web", "year": 2019, "is_available": False},
    {"id": 3, "title": "Database Design", "author": "Alice", "category": "database", "year": 2021, "is_available": True},
    {"id": 4, "title": "Networking Basics", "author": "Bob", "category": "network", "year": 2018, "is_available": True},
    {"id": 5, "title": "Advanced SQL", "author": "Charlie", "category": "database", "year": 2022, "is_available": False},
    {"id": 6, "title": "FastAPI Basic", "author": "Nguyen Van A", "category": "web", "year": 2023, "is_available": True},
]

@app.get("/books/statistics")
def get_statistics():
    total_books = len(books)
    available_books = sum(1 for b in books if b["is_available"])
    borrowed_books = sum(1 for b in books if not b["is_available"])
    return {
        "total_books": total_books,
        "available_books": available_books,
        "borrowed_books": borrowed_books
    }

@app.get("/books/categories")
def get_categories():
    categories = list(set(b["category"] for b in books))
    return {"categories": categories}

@app.get("/books/latest")
def get_latest_book():
    if not books:
        return {"message": "No books available"}
    latest_book = max(books, key=lambda b: b["year"])
    return latest_book
