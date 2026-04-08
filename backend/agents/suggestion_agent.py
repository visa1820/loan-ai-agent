def suggestion_agent(state):
    data = state["input"]

    if not state["eligible"]:
        state["suggestion"] = (
            f"Try reducing loan amount below {data['income']*20} "
            "or increase tenure for better approval chances."
        )
    else:
        state["suggestion"] = "You are eligible. Proceed with this loan."

    return state