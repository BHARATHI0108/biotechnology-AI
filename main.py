from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel
from dotenv import load_dotenv
import os

from groq import Groq   # ✅ Groq import

# Load env
load_dotenv()

# Create Groq client
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

app = FastAPI(title="Biotech Assistant")

class Question(BaseModel):
    prompt: str


@app.get("/")
def home():
    return FileResponse("index.html")


# ✅ Chat endpoint
@app.post("/chat")
def chat(q: Question):

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {
                "role": "user",
                "content": f"Explain clearly in biotechnology context: {q.prompt}"
            }
        ]
    )

    answer = response.choices[0].message.content
    return {"answer": answer}


# ✅ Quiz endpoint
@app.post("/quiz")
def quiz(q: Question):

    response = client.chat.completions.create(
        model="llama3-8b-8192",
        messages=[
            {
                "role": "user",
                "content": f"""
Create 3 multiple choice questions with answers
about biotechnology topic: {q.prompt}
"""
            }
        ]
    )

    quiz_output = response.choices[0].message.content
    return {"quiz": quiz_output}