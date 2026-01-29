import streamlit as st
from project import run_agent

# Page config
st.set_page_config(page_title="LangGraph Real-Time Analytics Agent")

st.title("🧠 Real-Time Analytics Agent")
st.write(
    "Ask questions, search the web, or run Python analytics "
    "using a LangGraph-powered AI agent."
)

# Input box
user_query = st.text_input("Enter your question:")

# Button
if st.button("Run Agent"):
    if user_query.strip() == "":
        st.warning("Please enter a question.")
    else:
        with st.spinner("Thinking..."):
            response = run_agent(user_query)

        st.subheader("Agent Response")
        st.write(response)
