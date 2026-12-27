from fastapi import FastAPI
app = FastAPI()

tasks = [{
    "id":1,
    "task":"wake up in the morning",
    "completed":False
},{
    "id":2,
    "task":"prepare your breakfast",
    "completed":True
}
]

@app.get("/")
def home():
    return "Welcome to the homepage"

@app.get("/tasks")
def get_tasks():
    return tasks

@app.post("/tasks")
def add_task():
    new_task = {
        "id":3,
        "task":"watch movie",
        "completed":True
    }
    tasks.append(new_task)
    return "Task added"

@app.put("/tasks/{task_id}")
def update_task(task_id:int):
    for task in tasks:
        if task["id"] == task_id:
            task["task"] = "updated task"
            task["completed"]=False
            return "task updated"
    return "task not found"

@app.delete("/tasks/{task_id}")
def delete_task(task_id:int):
    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            return "task deleted"
    return {"message":"task not found"}