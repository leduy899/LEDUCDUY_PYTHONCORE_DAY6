from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

# TASK1
class BookCreate(BaseModel):
    title: str
    author: str
    price: float
    pages: int

class BookResponse(BookCreate):
    id: int
#TASK2
books_db = []
book_id_counter = 1

@app.post("/books", response_model=BookResponse)
def create_book(book: BookCreate):
    global book_id_counter
    new_book = book.dict()
    new_book["id"] = book_id_counter
    books_db.append(new_book)
    book_id_counter += 1
    return new_book

@app.get("/books/{id}", response_model=BookResponse)
def get_book(id: int):
    for b in books_db:
        if b["id"] == id:
            return b
    raise HTTPException(status_code=404, detail="Book not found")
