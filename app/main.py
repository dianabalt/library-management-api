from fastapi import FastAPI

from app.routes import router as book_router


# Create the FastAPI app instance by providing metadata of title, description, and version.
app = FastAPI(
    title="Library Management API",
    description="A simple REST API for managing books in a library.",
    version="1.0.0"
)


# Include the book routes from routes.py.
# All book endpoints will start with /books.
app.include_router(book_router)


# Basic home route.
# This confirms that the API is running.
@app.get("/")
def root():
    return {
        "message": "Welcome to the Library Management API"
    }