def loan_agent(state):
    data = state["input"]

    loan_to_income = data["amount"] / (data["income"] * 12)

    state["loan_analysis"] = {
        "loan_to_income_ratio": loan_to_income
    }

    return state