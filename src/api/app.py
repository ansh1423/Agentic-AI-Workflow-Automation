from fastapi import FastAPI

app = FastAPI(title="Agentic AI Workflow Automation")

@app.get("/")
def health():
    return {"status": "running"}
