from fastapi import FastAPI
from pydantic import BaseModel

class TaskCreate(BaseModel):
    task:str
    completed:bool

app = FastAPI()

@app.get("/")
def home():
    return "welcome to th server"

@app.get("/tasks")