def disbursement_agent(state):
    if state["eligible"]:
        state["disbursement"] = {
            "status": "Disbursed",
            "amount": state["input"]["amount"],
            "account": "XXXX1234"
        }
    else:
        state["disbursement"] = {
            "status": "Not Disbursed"
        }

    return state