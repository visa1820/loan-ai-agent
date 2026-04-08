def document_agent(state):
    data = state["input"]

    # Mock logic
    if data["income"] >= 20000:
        state["documents_verified"] = True
    else:
        state["documents_verified"] = False

    return state