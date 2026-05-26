# Library Management API

This project is a simple REST API for managing books in a library. It was built using FastAPI and Python.

The API allows users to:

- Get all books
- Get a book by ID
- Get books by author name
- Get a book by ISBN number
- Add a new book
- Update an existing book
- Delete a book

This project uses an in-memory list for storing book data, so the data will reset when the server restarts.

---

## Technologies Used

- Python
- FastAPI
- Pydantic
- Uvicorn

---

## Project Structure

```text
library-management-api/
│
├── app/
│   ├── main.py
│   ├── models.py
│   └── routes.py
│
├── docs/
│   └── api-contract.md
│
├── README.md
└── requirements.txt
```

---

## How to Run the Project

### 1. Create and activate a virtual environment

```bash
python -m venv .venv
```

On Windows PowerShell:

```bash
.\.venv\Scripts\Activate.ps1
```

---

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

---

### 3. Run the FastAPI server

```bash
uvicorn app.main:app --reload
```

---

### 4. Open the API documentation

Once the server is running, open this in your browser:

```text
http://127.0.0.1:8000/docs
```

FastAPI automatically provides an interactive Swagger UI where the endpoints can be tested.

You can also view the ReDoc documentation here:

```text
http://127.0.0.1:8000/redoc
```

---

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/books/` | Get all books |
| GET | `/books/{book_id}` | Get a book by ID |
| GET | `/books/author/{author_name}` | Get books by author name |
| GET | `/books/isbn/{isbn}` | Get a book by ISBN |
| POST | `/books/` | Add a new book |
| PUT | `/books/{book_id}` | Update an existing book |
| DELETE | `/books/{book_id}` | Delete a book |

---

## Example Book Object

```json
{
  "id": 1,
  "title": "Clean Code",
  "author": "Robert C. Martin",
  "genre": "Programming",
  "year_published": 2008,
  "isbn": "9780132350884"
}
```

---

## Notes

This API is for demo and learning purposes. It does not use a real database. All book data is stored temporarily in memory while the server is running.