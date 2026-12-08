import streamlit as st
from agent import run_travel_agent

st.title("Agentic Travel Planner (MCP)")
query = st.text_input("Describe your trip")

if st.button("Plan My Trip"):
    with st.spinner("Agent working..."):
        output = run_travel_agent(query)
    st.subheader("Travel Plan")
    st.write(output)