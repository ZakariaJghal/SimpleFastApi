from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Person(BaseModel):
    name : str
    age : int


@app.post('/hello/{name}')
async def scoring_endpoint(name):
    return {'hello':'Zakaria'}