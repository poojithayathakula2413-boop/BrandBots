from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import requests

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

# Groq API
API_KEY = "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"
API_URL = "https://api.groq.com/openai/v1/chat/completions"


@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


@app.get("/generate")
def generate(type: str, idea: str):

    if type == "brand":
        prompt = f"Generate 5 creative brand names for {idea}"

    elif type == "logo":
        prompt = f"Suggest 3 logo ideas for a brand about {idea}"

    elif type == "marketing":
        prompt = f"Write short marketing content for {idea}"

    elif type == "design":
        prompt = f"Suggest colors and fonts for {idea}"

    else:
        prompt = idea

    payload = {
        "model": "llama-3.1-8b-instant",   # safer model
        "messages": [
            {"role": "user", "content": prompt}
        ]
    }

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    response = requests.post(API_URL, headers=headers, json=payload)

    print(response.text)   # helps debug errors

    data = response.json()

    if "choices" in data:
        result = data["choices"][0]["message"]["content"]
    else:
        result = str(data)

    return JSONResponse({"result": result})