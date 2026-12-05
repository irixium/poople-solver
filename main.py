from fastapi import FastAPI, Body
from fastapi.responses import FileResponse
from solver import solve as solver_function
app = FastAPI()

@app.post("/solve")
def solve(word: str = Body(...)):
    result = solver_function(word)
    if not result:
        return {"message": "No solution found"}
    return {"solution_path": result}

@app.get("/")
def serve_html():
    return FileResponse("index.html")
