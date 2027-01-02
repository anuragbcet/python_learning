from fastapi import FastAPI
import json

app = FastAPI()

@app.get("/")
def home():
    return {"welcome to the homepage"}


#helper function
def loads_data():
    with open("students.json","r") as file:
        return json.load(file)


@app.get("/students")
def students():
    return loads_data()

@app.get("/students/paginate")
def paginated_student(page:int,limit:int):
    start = (page-1)*limit
    end = start + limit
    students = loads_data()
    return students[start:end]

@app.get("/students/{student_id}")
def find_student(student_id):
    student_data = loads_data()
    for student in student_data:
        if student["ID"]==student_id:
            return student

    return {"Student not found"}


