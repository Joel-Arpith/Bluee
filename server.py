from fastapi import FastAPI
from fastapi.responses import FileResponse
import json

app = FastAPI()

with open("index.json") as f:
    FILES = json.load(f)

@app.get("/files")
def list_files():
    return FILES

@app.get("/files/{name}")
def get_file(name: str):
    for f in FILES:
        if f["name"] == name:
            return FileResponse(f["path"])
    return {"error": "not found"}
