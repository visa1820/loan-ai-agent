from langgraph.graph import StateGraph

from agents.onboarding_agent import onboarding_agent
from agents.loan_agent import loan_agent
from agents.eligibility_agent import eligibility_agent
from agents.decision_agent import decision_agent
from agents.suggestion_agent import suggestion_agent
from agents.document_agent import document_agent
from agents.disbursement_agent import disbursement_agent


def build_graph():

    builder = StateGraph(dict)

    builder.add_node("onboarding", onboarding_agent)
    builder.add_node("loan", loan_agent)
    builder.add_node("eligibility", eligibility_agent)
    builder.add_node("decision", decision_agent)
    builder.add_node("suggestion", suggestion_agent)
    builder.add_node("document", document_agent)
    builder.add_node("disbursement", disbursement_agent)

    builder.set_entry_point("onboarding")

    builder.add_edge("onboarding", "loan")
    builder.add_edge("loan", "document")
    builder.add_edge("document", "eligibility")
    builder.add_edge("eligibility", "decision")
    builder.add_edge("decision", "suggestion")
    builder.add_edge("suggestion", "disbursement")

    return builder.compile()