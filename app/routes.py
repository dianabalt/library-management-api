from fastapi import APIRouter, HTTPException, status
from typing import List

from app.models import BookCreate, BookUpdate, BookResponse, DeleteBookResponse


# APIRouter lets us group book-related routes in one file.
router = APIRouter(
    prefix="/books",
    tags=["Books"]
)


# This in-memory list acts like a temporary database.
# Since this is only a demo, the data will reset every time the server restarts.
books = [
    {
        "id": 1,
        "title": "Clean Code",
        "author": "Robert C. Martin",
        "genre": "Programming",
        "year_published": 2008,
        "isbn": "9780132350884"
    },
    {
        "id": 2,
        "title": "The Pragmatic Programmer",
        "author": "Andrew Hunt and David Thomas",
        "genre": "Programming",
        "year_published": 1999,
        "isbn": "9780201616224"
    },
    {
        "id": 3,
        "title": "Atomic Habits",
        "author": "James Clear",
        "genre": "Self-Help",
        "year_published": 2018,
        "isbn": "9780735211292"
    }
]


# This variable keeps track of the next ID to assign 
next_book_id = 4


# Helper function to find a book by ID.
def find_book_by_id(book_id: int):
    for book in books:
        if book["id"] == book_id:
            return book
    return None


# Helper function to find a book by ISBN.
def find_book_by_isbn(isbn: str):
    for book in books:
        if book["isbn"] == isbn:
            return book
    return None


# GET /books
# Returns all books in the library.
@router.get(
    "/",
    response_model=List[BookResponse],
    status_code=status.HTTP_200_OK
)
def get_all_books():
    return books


# GET /books/{book_id}
# Returns one book by its ID.
@router.get(
    "/{book_id}",
    response_model=BookResponse,
    status_code=status.HTTP_200_OK
)
def get_book_by_id(book_id: int):
    book = find_book_by_id(book_id)

    if book is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Book not found."
        )

    return book


# GET /books/author/{author_name}
# Returns all books written by a specific author.
@router.get(
    "/author/{author_name}",
    response_model=List[BookResponse],
    status_code=status.HTTP_200_OK
)
def get_books_by_author(author_name: str):
    matching_books = [
        book for book in books
        if book["author"].lower() == author_name.lower()
    ]

    if not matching_books:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No books found for this author."
        )

    return matching_books


# GET /books/isbn/{isbn}
# Returns one book by its ISBN number.
@router.get(
    "/isbn/{isbn}",
    response_model=BookResponse,
    status_code=status.HTTP_200_OK
)
def get_book_by_isbn(isbn: str):
    book = find_book_by_isbn(isbn)

    if book is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Book not found with this ISBN."
        )

    return book


# POST /books
# Adds a new book to the in-memory list.
@router.post(
    "/",
    response_model=BookResponse,
    status_code=status.HTTP_201_CREATED
)
def add_book(new_book: BookCreate):
    global next_book_id

    # Prevent duplicate ISBN numbers.
    existing_book = find_book_by_isbn(new_book.isbn)

    if existing_book is not None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="A book with this ISBN already exists."
        )

    # Convert the Pydantic model into a dictionary.
    book_to_add = new_book.model_dump()

    # Add an ID to the new book.
    book_to_add["id"] = next_book_id

    # Save the new book in the in-memory list.
    books.append(book_to_add)

    # Increase the ID counter for the next book.
    next_book_id += 1

    return book_to_add


# PUT /books/{book_id}
# Updates an existing book by ID.
@router.put(
    "/{book_id}",
    response_model=BookResponse,
    status_code=status.HTTP_200_OK
)
def update_book(book_id: int, updated_book: BookUpdate):
    book = find_book_by_id(book_id)

    if book is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Book not found."
        )

    # Check whether another book already has the requested ISBN.
    for existing_book in books:
        if existing_book["isbn"] == updated_book.isbn and existing_book["id"] != book_id:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Another book already uses this ISBN."
            )

    # Update the book fields.
    book["title"] = updated_book.title
    book["author"] = updated_book.author
    book["genre"] = updated_book.genre
    book["year_published"] = updated_book.year_published
    book["isbn"] = updated_book.isbn

    return book


# DELETE /books/{book_id}
# Deletes a book by ID.
@router.delete(
    "/{book_id}",
    response_model=DeleteBookResponse,
    status_code=status.HTTP_200_OK
)
def delete_book(book_id: int):
    book = find_book_by_id(book_id)

    if book is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Book not found."
        )

    books.remove(book)

    return {
        "message": "Book deleted successfully.",
        "deleted_book": book
    }