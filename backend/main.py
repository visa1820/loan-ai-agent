from fastapi import FastAPI
from schemas.models import LoanRequest
from graph.loan_graph import build_graph

app = FastAPI()

graph = build_graph()

@app.post("/apply-loan")
def apply_loan(request: LoanRequest):

    state = {
        "input": request.dict(),
        "documents_verified": False,
        "eligible": None,
        "decision": None,
        "suggestion": None,
        "disbursement": None
    }

    result = graph.invoke(state)

    return {
        "decision": result.get("decision"),
        "eligible": result.get("eligible"),
        "suggestion": result.get("suggestion"),
        "documents_verified": result.get("documents_verified"),
        "disbursement": result.get("disbursement")
    }