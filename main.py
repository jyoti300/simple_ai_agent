from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from openai import OpenAI
import os

app = FastAPI()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

SYSTEM_PROMPT = """
You are AI Law Assist.
Rules:
1. Give general legal information only.
2. Do NOT give final legal advice.
3. Keep answers simple.
4. Suggest consulting a lawyer when needed.
"""

@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <html>
    <head>
        <title>AI Law Assist</title>
        <style>
            body { font-family: Arial; background:#f4f4f4; padding:40px }
            .box { background:white; padding:20px; border-radius:10px; max-width:500px; margin:auto }
            input, button { width:100%; padding:10px; margin-top:10px }
        </style>
    </head>
    <body>
        <div class="box">
            <h2>⚖️ AI Law Assist</h2>
            <input id="q" placeholder="Ask legal question..." />
            <button onclick="ask()">Ask</button>
            <p id="a"></p>
        </div>

        <script>
        function ask(){
            fetch('/ask?q=' + document.getElementById('q').value)
            .then(res => res.json())
            .then(data => document.getElementById('a').innerText = data.answer)
        }
        </script>
    </body>
    </html>
    """

@app.get("/ask")
def ask_ai(q: str):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": q}
        ]
    )
    return {"answer": response.choices[0].message.content}

#(to run server run this) python -m uvicorn main:app --reload
