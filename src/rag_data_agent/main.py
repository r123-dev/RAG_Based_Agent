from fastapi import FastAPI
from src.rag_data_agent.routes import upload, chat, reports

app = FastAPI(title="Agentic Data Copilot")

app.include_router(upload.router)
app.include_router(chat.router)
app.include_router(reports.router)


@app.get("/")
def home():
    return {"message": "Backend running"}