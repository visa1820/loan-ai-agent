def onboarding_agent(state):
    data = state["input"]

    if data["age"] < 18:
        state["error"] = "Applicant must be 18+"
        return state

    if data["income"] < 10000:
        state["error"] = "Income too low"
        return state

    state["onboarding"] = "validated"
    return state