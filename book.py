# This is a sample FastAPI application that demonstrates how to create static and dynamic paths for a book database. It includes endpoints to retrieve all books, retrieve a specific book by title, and retrieve books by category.

from fastapi import Body, FastAPI
from typing import Optional, List

app = FastAPI()
# Mock database
BOOKS = [
    {'title': 'Title One', 'author': 'Author One', 'category': 'science'},
    {'title': 'Title Two', 'author': 'Author Two', 'category': 'science'},
    {'title': 'Title Three', 'author': 'Author Three', 'category': 'history'},
    {'title': 'Title Four', 'author': 'Author Four', 'category': 'math'},
    {'title': 'Title Five', 'author': 'Author Five', 'category': 'math'},
    {'title': 'Title Six', 'author': 'Author Two', 'category': 'math'}
]


@app.get("/books")

def read_all_books():
    return BOOKS

@app.get("/books/{book_author}")
async def read_books_by_author(book_author:str):
    books_to_return=[]

    for book in BOOKS:
        if (book.get("author").casefold()==book_author.casefold()):
            books_to_return.append(book)
    return books_to_return



#query parameters 
@app.get("/books/")
async def read_books_by_category(category:str):
    books_to_return=[]

    for book in BOOKS:
        if (book.get("category").casefold()==category.casefold()):
            books_to_return.append(book)
    return books_to_return

#path and query parameters
@app.get("/books/{book_author}/")
async def read_books_by_author_and_category(book_author:str,category:Optional[str]=None):
    books_to_return=[]

    for book in BOOKS:
        if (book.get("author").casefold()==book_author.casefold() and (category is None or book.get("category").casefold()==category.casefold())):
            books_to_return.append(book)
    return books_to_return

@app.post("/books/create_book")
async def create_book(new_book:List[dict]=Body()):
    BOOKS.extend(new_book)
    return new_book

@app.put("/books/update_book")
async def update_book(updated_book=Body()):
    for i in range(len(BOOKS)):
        if BOOKS[i].get('title').casefold() == updated_book.get('title').casefold():
            BOOKS[i] = updated_book
            return updated_book
        

@app.delete("/books/delete_book/{book_title}")
async def delete_book(book_title:str):
    for i in range(len(BOOKS)):
        if BOOKS[i].get('title').casefold() == book_title.casefold():
            BOOKS.pop(i)
            break
            