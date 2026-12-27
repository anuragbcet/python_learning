from fastapi import FastAPI

app = FastAPI()



@app.get('/')
def home():
    return "welcome to my fastapi homepage"


@app.get('/about')
def about():
    return {
        "name":"Anurag kumar",
        "age":36,
        "address":"new delhi"
    }