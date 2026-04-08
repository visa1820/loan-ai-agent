from utils.openai_client import call_llm

def decision_agent(state):
    data = state["input"]

    prompt = f"""
    You are a bank loan officer.

    Customer Details:
    Name: {data['name']}
    Income: {data['income']}
    Loan Amount: {data['amount']}
    Tenure: {data['tenure']}
    Eligibility: {state['eligible']}
    Reason: {state.get('eligibility_reason')}

    Tasks:
    1. Approve or Reject loan
    2. Give clear reason
    3. Suggest interest rate
    4. Estimate EMI

    Return JSON format:
    {{
        "status": "...",
        "reason": "...",
        "interest_rate": "...",
        "emi": "..."
    }}
    """

    response = call_llm(prompt)

    state["decision"] = response
    return state