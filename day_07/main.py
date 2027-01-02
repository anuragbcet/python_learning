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