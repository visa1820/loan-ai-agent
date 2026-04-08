from pydantic import BaseModel

class LoanRequest(BaseModel):
    name: str
    age: int
    income: float
    employment_type: str

    loan_type: str
    amount: float
    tenure: int

    preferred_interest: float