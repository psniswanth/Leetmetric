from fastapi import FastAPI
from .greeting import greet

app = FastAPI()


@app.get("/")
def read_root():
    return {"message": greet("world")}


@app.get("/greeting/{name}")
def func1(name: str):
    return {"message": greet(name)}




