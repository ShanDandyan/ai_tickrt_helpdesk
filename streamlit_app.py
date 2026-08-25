import streamlit as st
from model import predict_ticket

st.set_page_config(page_title="AI Ticket Helpdesk", page_icon="🎫")
st.title("🎫 AI Ticket Helpdesk")
st.write("Classify a support ticket and generate an approved knowledge-base response.")

ticket = st.text_area(
    "Enter a support ticket",
    placeholder="Example: I can't log in because my password is incorrect."
)

threshold = st.slider("Confidence threshold", 0.30, 0.95, 0.55, 0.05)

if st.button("Analyze ticket", type="primary") and ticket.strip():
    result = predict_ticket(ticket, threshold)

    st.subheader("Prediction")
    col1, col2, col3 = st.columns(3)
    col1.metric("Category", result["category"])
    col2.metric("Intent", result["intent"])
    col3.metric("Confidence", f'{result["confidence"]:.1%}')

    if result["status"] == "auto_answered":
        st.success("Auto-answer approved")
    else:
        st.warning("Human review required")

    st.subheader("Suggested response")
    st.info(result["answer"])
