from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return{"message": "Hello ,World!"}

@app.get("/about")
def about():
    return{"message":"I am Samrachana Rai"}

@app.get("/student")
def Student():
    return{
        "message": "I am student", 
        "Name": "Samrachana rai ",
        " Age ":"18" ,
           }
@app.get("/student/{student_id}")
def get_student(student_id:int):
    return{
        "message":"Students details",
        "student_id":student_id
    }

@app.get("/products")
def Products():
    return{
        "product_name":"Laptop ",
        "price": 128338,
        "brand":"Dell",
        "Available":True
    }