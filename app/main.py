from fastapi import FastAPI
app = FastAPI()

@app.get("/")
def root():
    return {"message": "Hello World"}

@app.post("/login")
def login():
    return {"token": "abc123"}

@app.get("/users")
def get_users():
    return [{"id": 1,"name": "Alice"},
        {"id": 2,"name": "Bob"},
        {"id": 3,"name": "Charlie"},
        {"id": 4,"name": "David"},
        {"id": 5,"name": "Eve"}
    ]

@app.post("/users")
def create_user():
    return {"id": 2, "name": "Bob"}