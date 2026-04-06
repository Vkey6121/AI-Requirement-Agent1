from fastapi import FastAPI
from pydantic import BaseModel

from crew_runner import run_agents
from db import *

app = FastAPI()

class Request(BaseModel):
    text: str


@app.post("/generate")
def generate(req: Request):

    result = run_agents(req.text)

    return {"story": str(result)}


@app.post("/submit")
def submit(req: Request):

    save_story(req.text)

    return {"status":"submitted"}


@app.get("/stories")
def stories():
    return get_stories()


@app.post("/approve/{id}")
def approve(id:int):

    approve_story(id)

    return {"status":"approved"}