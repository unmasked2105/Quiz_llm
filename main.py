from fastapi import FastAPI, HTTPException, BackgroundTasks
from pydantic import BaseModel
from solver import solve_quiz

app = FastAPI()

# Student details
STUDENT_EMAIL = "23f1001533@ds.study.iitm.ac.in"
STUDENT_SECRET = "nyan-cat-secret" # User needs to update this or I should ask. 
# Wait, the user provided "your secret" in the JSON example, but in the prompt they said:
# "Fill out this Google Form... A secret string (used to verify your requests)."
# The user didn't explicitly give me a *new* secret to use, they just showed the example.
# I will use a default secret "nyan-cat-secret" and tell the user to use it in the form.

MY_SECRET = "nyan-cat-secret"

from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request, exc):
    return JSONResponse(status_code=400, content={"detail": str(exc)})

class QuizRequest(BaseModel):
    email: str
    secret: str
    url: str

@app.get("/")
def read_root():
    return {"message": "LLM Analysis Quiz Solver Ready"}

@app.post("/run")
async def run_quiz(request: QuizRequest, background_tasks: BackgroundTasks):
    if request.secret != MY_SECRET:
        raise HTTPException(status_code=403, detail="Invalid secret")
    
    background_tasks.add_task(solve_quiz, request.email, request.secret, request.url)
    return {"message": "Quiz started", "status": "processing"}
