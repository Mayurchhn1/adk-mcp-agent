from fastapi import FastAPI
from tool import fetch_data

app = FastAPI()

@app.get("/")
def home():
    return {"message": "ADK MCP Agent Running"}

@app.get("/query")
def query(q: str):
    result = fetch_data(q)
    return {
        "query": q,
        "result": result
    }