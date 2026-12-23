"""Streamlit user interface. This is the file you deploy."""
import os

# Must be set before CrewAI is imported
os.environ["CREWAI_DISABLE_TELEMETRY"] = "true"
os.environ["CREWAI_TRACING_ENABLED"] = "false"

import streamlit as st

from research_agent import write_report
from search_tool import search_web

st.set_page_config(page_title="AI Research Agent", page_icon="🔎")
st.title("AI Research Agent")
st.write("Enter a topic and get a research report with sources.")

try:
    api_key = st.secrets["GROQ_API_KEY"]
except (KeyError, FileNotFoundError):
    st.error("GROQ_API_KEY is missing. Add it in your app's Settings, under Secrets.")
    st.stop()

topic = st.text_input("Research topic", placeholder="AI in healthcare in 2026", max_chars=200)

if st.button("Write report", type="primary"):
    if not topic.strip():
        st.warning("Please enter a topic first.")
    else:
        try:
            with st.spinner("Searching the web..."):
                results = search_web(topic)
            if not results:
                st.warning("No search results. Try different words.")
            else:
                with st.spinner("Writing your report..."):
                    st.session_state.report = write_report(topic, results, api_key)
        except Exception as e:
            st.error(f"Something went wrong. Wait a minute and try again.\n\nDetails: {e}")

# session_state keeps the report on screen after you click Download
if "report" in st.session_state:
    st.markdown(st.session_state.report)
    st.download_button("Download report", st.session_state.report, "report.md", "text/markdown")
