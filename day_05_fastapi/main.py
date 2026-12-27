from fastapi import FastAPI

app = FastAPI()

user = []

@app.get('/')
def home():
    return "welcome to my fastapi homepage"


@app.get('/about')
def about():
    return {user.json()}

@app.post('/adduser')
def adduser():
    user.append({
        "name":"Anurag kumar",
        "age":36,
        "role":"python developer"
    }
    )
    return user

