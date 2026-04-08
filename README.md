# 🏦 AI Loan Processing Agent (One-Click AI System)

## 🚀 Overview

This project is an **AI-powered loan processing system** that automates the complete loan lifecycle — from customer onboarding to loan disbursement — using an **agentic workflow (LangGraph)**.

With a **single click**, the system evaluates loan eligibility, generates AI-based decisions, and simulates disbursement with full explainability.

---

## 🎯 Key Features

* 🔹 One-click AI loan processing
* 🔹 Customer onboarding & validation
* 🔹 Loan analysis (loan-to-income ratio)
* 🔹 Document verification (rule-based)
* 🔹 Eligibility decision logic
* 🔹 AI-powered approval/rejection (LLM)
* 🔹 Smart loan suggestions
* 🔹 Loan disbursement simulation
* 🔹 Streamlit UI (interactive dashboard)

---

## 🧠 Architecture

The system follows a **multi-agent architecture using LangGraph**, where each step is handled by a dedicated agent.

### 🔄 Workflow

```
User Input (Streamlit UI)
        ↓
FastAPI Backend (/apply-loan)
        ↓
LangGraph Workflow
        ↓
[Onboarding Agent]
        ↓
[Loan Agent]
        ↓
[Document Agent]
        ↓
[Eligibility Agent]
        ↓
[Decision Agent (LLM)]
        ↓
[Suggestion Agent]
        ↓
[Disbursement Agent]
        ↓
Final Output (JSON Response)
```

---

## 🧩 Project Structure

```
loan-ai-agent/
│
├── backend/
│   ├── agents/
│   │   ├── onboarding_agent.py
│   │   ├── loan_agent.py
│   │   ├── document_agent.py
│   │   ├── eligibility_agent.py
│   │   ├── decision_agent.py
│   │   ├── suggestion_agent.py
│   │   ├── disbursement_agent.py
│   │
│   ├── graph/
│   │   └── loan_graph.py
│   │
│   ├── schemas/
│   │   └── models.py
│   │
│   ├── utils/
│   │   └── openai_client.py
│   │
│   ├── main.py
│   ├── app.py (Streamlit UI)
│   └── .env
│
├── requirements.txt
├── README.md
└── EXPLANATION.md
```

---

## ⚙️ Tech Stack

| Layer        | Technology |
| ------------ | ---------- |
| Frontend     | Streamlit  |
| Backend      | FastAPI    |
| AI Framework | LangGraph  |
| LLM          | OpenAI     |
| Data Models  | Pydantic   |

---

## 🤖 AI Workflow Details

### 1. Onboarding Agent

Validates user data (age, income)
👉 Rejects invalid applications early 

---

### 2. Loan Agent

Calculates loan-to-income ratio
👉 Used for eligibility decisions 

---

### 3. Document Agent

Simulates document verification
👉 Based on income threshold 

---

### 4. Eligibility Agent

Determines approval conditions
👉 Uses:

* Document verification
* Loan ratio 

---

### 5. Decision Agent (LLM)

Uses OpenAI to:

* Approve / Reject loan
* Provide explanation
* Suggest interest rate & EMI 

---

### 6. Suggestion Agent

Provides recommendations if rejected
👉 Example:

* Reduce loan amount
* Increase tenure 

---

### 7. Disbursement Agent

Simulates loan disbursement
👉 Outputs final result 

---

## 📥 API Endpoint

### POST `/apply-loan`

#### Request Body

```json
{
  "name": "Vignesh",
  "age": 25,
  "income": 50000,
  "employment_type": "Salaried",
  "loan_type": "Personal",
  "amount": 300000,
  "tenure": 24,
  "preferred_interest": 10
}
```

---

#### Response

```json
{
  "eligible": true,
  "documents_verified": true,
  "decision": "...AI response...",
  "suggestion": "...",
  "disbursement": {...}
}
```

---

## ⚙️ Setup Instructions

### 1. Clone Repository

```bash
git clone <your-repo-link>
cd loan-ai-agent/backend
```

---

### 2. Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

Dependencies used: 

---

### 4. Add Environment Variables

Create `.env` file:

```
OPENAI_API_KEY=your_api_key_here
```

---

### 5. Run Backend

```bash
uvicorn main:app --reload
```

---

### 6. Run Frontend

```bash
streamlit run app.py
```

---

## 🖥️ UI Features

* One-click AI processing
* Real-time decision output
* Credit evaluation
* AI explanation
* Suggestions
* Disbursement details

---

## 🎯 Use Case

This project demonstrates how AI can automate:

* Loan underwriting
* Risk assessment
* Decision support systems
* Financial workflow automation

---

## 🔮 Future Improvements

* Credit score enhancement
* RAG-based policy integration
* Deployment (Docker / Cloud)
* Multi-user support

---

## 👨‍💻 Author

AI Developer Assignment Submission
Built using FastAPI, LangGraph, and OpenAI.
