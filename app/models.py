from pydantic import BaseModel, Field


# This model represents the data needed when ADDING a new book.
# The user does NOT provide an ID because the API will create it.
class BookCreate(BaseModel):
    title: str = Field(..., min_length=1, description="Title of the book") #requires minimum length of 1 to ensure title exists
    author: str = Field(..., min_length=1, description="Author of the book") #requires minimum length of 1 to ensure author exists
    genre: str = Field(..., min_length=1, description="Genre of the book") #requires minimum length of 1 to ensure genre exists
    year_published: int = Field(..., gt=0, description="Year the book was published") #gt represents greater than 0 to ensure a positive year
    isbn: str = Field(..., min_length=10, description="ISBN number of the book") #ISBN numbers are 10 or 13 characters long, so we  a minimum length of 10 is required


# This model represents the data needed when UPDATING an existing book.
# For this beginner version, all fields are required during an update.
class BookUpdate(BaseModel):
    title: str = Field(..., min_length=1, description="Updated title of the book")
    author: str = Field(..., min_length=1, description="Updated author of the book")
    genre: str = Field(..., min_length=1, description="Updated genre of the book")
    year_published: int = Field(..., gt=0, description="Updated published year")
    isbn: str = Field(..., min_length=10, description="Updated ISBN number")


# This model represents a complete book returned by the API.
# It includes the ID because saved books have IDs.
class BookResponse(BaseModel):
    id: int
    title: str
    author: str
    genre: str
    year_published: int
    isbn: str

# This model represents the response for deleting a book.
# It includes a message and the details of the deleted book.
class DeleteBookResponse(BaseModel):
    message: str
    deleted_book: BookResponse