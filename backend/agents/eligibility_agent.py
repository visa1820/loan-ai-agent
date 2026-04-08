def eligibility_agent(state):
    data = state["input"]
    ratio = state["loan_analysis"]["loan_to_income_ratio"]

    if not state["documents_verified"]:
        state["eligible"] = False
        state["eligibility_reason"] = "Documents not verified"
        return state

    if ratio > 5:
        state["eligible"] = False
        state["eligibility_reason"] = "High loan-to-income ratio"
    else:
        state["eligible"] = True
        state["eligibility_reason"] = "Eligible based on income"

    return state