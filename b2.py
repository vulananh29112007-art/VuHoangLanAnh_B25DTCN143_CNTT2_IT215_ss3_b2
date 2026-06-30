from fastapi import FastAPI
app = FastAPI()
books = [
    {
    "id": 1,
    "title": "Python Basic",
    "author": "Nguyen Van A",
    "category": "programming",
    "year": 2022,
    "is_available": True
  },
   {
    "id": 2,
    "title": "Web API Design",
    "author": "Tran Van B",
    "category": "web",
    "year": 2021,
    "is_available": False
  }
]

@app.get('/books/available')
def get_avai():
    list_avai = []
    
    for book in books:
        if book['is_available'] == True:
            list_avai.append(book)

    return list_avai
@app.get('/books/borrowed')
def get_bor():
    list_bor = []
    for book in books:
        if book['is_available'] == False:
            list_bor.append(book)
    return list_bor