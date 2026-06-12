from fastapi import FastAPI
from src.orchestrator.langgraph_workflow import LangGraphWorkflow

app = FastAPI(title="Agentic AI Workflow Automation")

workflow = LangGraphWorkflow()

@app.get("/")
def health():
    return {"status": "healthy"}

@app.get("/run")
def run(task: str):
    return workflow.execute(task)
