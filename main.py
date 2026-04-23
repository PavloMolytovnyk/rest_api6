from fastapi import FastAPI

from auth.router import router as auth_router
from books.router import router as books_router

app = FastAPI()

app.include_router(auth_router, prefix="/auth", tags=["Auth"])
app.include_router(books_router, prefix="/books", tags=["Books"])