from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Welcome to fastapi"}


@app.get("/employees")
def get_employees():
    return {"employess": ["Anu" ,"Ravi"]}
