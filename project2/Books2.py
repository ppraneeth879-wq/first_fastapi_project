from fastapi import FastAPI,Body
from pydantic import BaseModel

app = FastAPI()

class Book:
    id: int
    title: str
    author: str
    description: str
    rating: int

    def __init__(self, id, title, author, description, rating):
        self.id = id
        self.title = title
        self.author = author
        self.description = description
        self.rating = rating
        
class BookRequest(BaseModel):
    id: int
    title: str
    author: str
    description: str
    rating: int
#ok

BOOKS = [
    Book(1, 'Computer Science Pro', 'codingwithroby', 'A very nice book!', 5),
    Book(2, 'Be Fast with FastAPI', 'codingwithroby', 'A great book!', 5),
    Book(3, 'Master Endpoints', 'codingwithroby', 'An awesome book!', 5),
    Book(4, 'HP1', 'Author 1', 'Book Description', 2),
    Book(5, 'HP2', 'Author 2', 'Book Description', 3),
    Book(6, 'HP3', 'Author 3', 'Book Description', 1),
]

@app.get("/test-ap-endpoint")
async def first_api_test():
    return BOOKS 

@app.post("/first_post")
async def first_post(book_request : BookRequest):
    new_book = Book(**book_request.dict())
    """
    the **book_request.dict() expands the book_request
    datatypes into index, values and gives a book with the values from book_request
    """ 
    
    print(type(new_book))
    BOOKS.append(new_book)
    
    