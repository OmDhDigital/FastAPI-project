from datetime import datetime
from fastapi import FastAPI, HTTPException
from models import Users, UserCreate
from fastapi.responses import JSONResponse
from fastapi.requests import Request
import logging
import asyncio

logging.basicConfig(level=logging.INFO)

app = FastAPI()

users = []
# Users(id=1, name="John", email="john@gmail.com", createdAt= "2026-04-13T10:00:00"),
#          Users(id=2, name="Jane", email="jane@gmail.com", createdAt= "2026-04-13T10:00:00"),
#          Users(id=3, name="Doe", email="doe@gmail.com", createdAt= "2026-04-13T10:00:00"),
#          Users(id=4, name="Smith", email="smith@gmail.com", createdAt= "2026-04-13T10:00:00")]

current_id = len(users) + 1

#To get all the users
@app.get("/users")
async def get_all_users():
    logging.info("Fetching all users")
    await asyncio.sleep(1)  # Simulate async operation
    return users


#To get a user by ID
@app.get("/users/{user_id}")
async def get_user_by_id(user_id : int):
    logging.info(f"Fetching user with ID: {user_id}")
    await asyncio.sleep(1)  # Simulate async operation
    for user in users:
        if user_id == user.id:
            logging.info(f"User found: {user}")
            return user
    logging.error(f"User with ID {user_id} not found")   
    raise HTTPException(status_code = 404, detail = "User not found")


#To create a new user
@app.post("/users", status_code = 201)
def create_user(user: UserCreate):
    logging.info(f"Attempting to create user: {user}")
    global current_id

    # email uniqueness
    for existing_user in users:
        if user.email == existing_user.email:
            logging.warning(f"Attempt to create user with existing email: {user.email}")
            raise HTTPException(status_code = 400, detail = "User with this email already exists")

    # basic email check
    if "@" not in user.email or "." not in user.email:
        logging.warning(f"Attempt to create user with invalid email format: {user.email}")
        raise HTTPException(status_code = 400, detail = "Invalid email format")

    new_user = Users(
        id=current_id,
        name=user.name,
        email=user.email,
        createdAt=datetime.utcnow().isoformat()
    )

    users.append(new_user)
    current_id += 1

    logging.info(f"User created successfully: {new_user}")
    return new_user


#To update an existing user
@app.put("/users/{user_id}")
def update_user(user_id: int, user: UserCreate):
    logging.info(f"Attempting to update user with ID: {user_id}")

    for i in range(len(users)):
        if users[i].id == user_id:

            for existing_user in users:
                if not user.name.strip():
                     logging.warning("Name is empty")
                     raise HTTPException(status_code=400, detail="Name is required")
                
                 # check email uniqueness (excluding current user)
                if existing_user.email == user.email and existing_user.id != user_id:
                    logging.warning(f"Attempt to update user with existing email: {users[i].email}")
                    raise HTTPException(status_code = 400, detail = "User with this email already exists")

            # basic email validation
            if "@"  not in user.email or "." not in user.email:
                logging.warning(f"Attempt to update user with invalid email format: {user.email}")

                raise HTTPException(status_code = 400, detail = "Invalid email format")
            updated_user = Users(
                id=user_id,
                name=user.name,
                email=user.email,
                createdAt=users[i].createdAt  # preserve old timestamp
            )

            users[i] = updated_user
            logging.info(f"User updated successfully: {updated_user}")  
            return updated_user
    logging.error(f"User with ID {user_id} not found for update")
    raise HTTPException(status_code = 404, detail = "User not found")


#To delete a user
@app.delete("/users/{user_id}")
def delete_user(user_id: int):
    logging.info(f"Attempting to delete user with ID: {user_id}")
    for i in range (len(users)):
        if user_id == users[i].id:
            del users[i]
            logging.info(f"User deleted successfully: {user_id}")
            return {"message": "User deleted successfully"}    
    raise HTTPException(status_code = 404, detail = "User not found")


#Custom exception handler for HTTPException
@app.exception_handler(HTTPException)
async def custom_http_exception_handler(request: Request, exc: HTTPException):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": exc.detail,
            "status": exc.status_code
        }
    )


