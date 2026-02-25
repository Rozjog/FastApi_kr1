from fastapi import FastAPI
from fastapi.responses import HTMLResponse 
from pathlib import Path
app = FastAPI()
@app.get("/")
async def root():
    html_path = Path("index.html")
    with open(html_path, "r", encoding="utf-8") as file:
        html_content = file.read()
    return html_content