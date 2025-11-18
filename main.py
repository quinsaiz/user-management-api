from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional

# Create FastAPI instance
app = FastAPI()

# Define Pydantic models for user data
class UserCreate(BaseModel):
    name: str
    email: str
    age: int

# Define Pydantic model for user update
class UserUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None
    age: Optional[int] = None

# Create a simple in-memory database
users_db = {}

# Define a root endpoint
@app.get("/")
def read_root():
    return {"message": "Hello, its my first API!", "status": "success"}

# Define an endpoint to read user information
@app.get("/users/{user_id}")
def read_user(user_id: int, name: str = "Guest"):
    return {"user_id": user_id,
            "name": name,
            "welcome_message": f"Welcome {name}!"
    }

# Define an endpoint to create a new user
@app.post("/users/")
def create_user(user_data: UserCreate):
    user_id = len(users_db) + 1
    users_db[user_id] = user_data.model_dump()
    return {
        "status": "User created",
        "user_id": user_id,
        "user": user_data.model_dump()
    }

# Define an endpoint to update user information
@app.put("/users/{user_id}")
def update_user(user_id: int, user_data: UserUpdate):
    return {
        "status": "User updated",
        "user_id": user_id,
        "received_data": user_data.model_dump(exclude_unset=True)
    }

# Define an endpoint to delete a user
@app.delete("/users/{user_id}")
def delete_user(user_id: int, hard_delete: bool = False):
    deleted_type = "hard deleted" if hard_delete else "soft deleted"
    return {
        "status": f"User {deleted_type}",
        "user_id": user_id
    }