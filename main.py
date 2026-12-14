
from fastapi import FastAPI, Request, Depends, Form
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from sqlalchemy.orm import Session
from database import engine, Base, get_db
from models import User
from pwdlib import PasswordHash

app = FastAPI()

# Create database tables
Base.metadata.create_all(bind=engine)

# HTML templates
templates = Jinja2Templates(directory="template")

# CSS files
app.mount("/static", StaticFiles(directory="static"), name="static")

# Password hashing
password_hash = PasswordHash.recommended()


# Display login page
@app.get("/")
def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"message": ""}
    )


# Handle login form
@app.post("/login")
def login(
    request: Request,
    username: str = Form(...),
    password: str = Form(...),
    db: Session = Depends(get_db)
):

    # Find username in database
    user = db.query(User).filter(
        User.username == username
    ).first()

    # Check username and password
    if user and password_hash.verify(password, user.password):

        return templates.TemplateResponse(
            request=request,
            name="index.html",
            context={"message": "Login successful! Welcome back."}
        )

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"message": "Invalid username or password."}
    )


# @app.get("/")
# def home():
#     return{"message": "Hello ,World!"}

# @app.get("/about")
# def about():
#     return{"message":"I am Samrachana Rai"}

# @app.get("/student")
# def Student():
#     return{
#         "message": "I am student", 
#         "Name": "Samrachana rai ",
#         " Age ":"18" ,
#            }
# @app.get("/student/{student_id}")
# def get_student(student_id:int):
#     return{
#         "message":"Students details",
#         "student_id":student_id
#     }

# @app.get("/products")
# def Products():
#     return{
#         "product_name":"Laptop ",
#         "price": 128338,
#         "brand":"Dell",
#         "Available":True
#     }