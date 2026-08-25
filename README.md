# AI Ticket Helpdesk

A starter AI helpdesk that:
- classifies support tickets by intent
- retrieves an approved knowledge-base answer
- uses a confidence threshold for human escalation
- exposes a FastAPI endpoint
- includes a simple Streamlit UI

## Intents
- password_reset
- check_leave_balance
- account_locked
- request_leave
- payslip_access

## Run

```bash
pip install -r requirements.txt
uvicorn app:app --reload
```

For the UI:
```bash
streamlit run streamlit_app.py
```

API:
`POST /predict`
```json
{"ticket": "I forgot my password"}
```
