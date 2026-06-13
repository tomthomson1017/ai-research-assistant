import streamlit as st
import os
from pipeline import run_research_pipeline

st.set_page_config(page_title="AI Research Assistant", page_icon="🔬")

st.title("🔬 Multi-Agent AI Research Assistant")
st.caption("Powered by LangChain + OpenAI + Tavily — 4 AI agents working together")

with st.expander("ℹ️ How it works"):
    st.markdown("""
    This app uses **4 specialised AI agents** working in sequence:
    1. 🔍 **Search Agent** — finds relevant web sources via Tavily
    2. 📖 **Summariser Agent** — reads and summarises each source
    3. 🧠 **Analyst Agent** — identifies themes, conflicts, and gaps
    4. ✍️ **Report Agent** — writes a structured professional report
    """)

question = st.text_area(
    "Enter your research question",
    height=100,
    placeholder="e.g. What are the latest developments in AI regulation in the EU?"
)

if st.button("🚀 Run Research Pipeline"):
    if not question.strip():
        st.error("Please enter a research question.")
    else:
        progress_box = st.empty()
        status_messages = []

        def update_progress(message):
            status_messages.append(message)
            progress_box.markdown("\n\n".join(status_messages))

        with st.spinner("Running 4-agent research pipeline..."):
            try:
                results = run_research_pipeline(question, update_progress)
            except Exception as e:
                st.error(f"Pipeline error: {e}")
                st.stop()

        progress_box.empty()
        st.success("✅ Research complete!")

        st.markdown("---")
        tab1, tab2, tab3, tab4 = st.tabs([
            "📄 Report", "🧠 Analysis", "📖 Summary", "🔍 Raw Sources"
        ])

        with tab1:
            st.markdown(results["report"])

        with tab2:
            st.markdown(results["analysis"])

        with tab3:
            st.markdown(results["summary"])

        with tab4:
            st.text(results["search"])

        st.download_button(
            label="⬇️ Download Report",
            data=results["report"],
            file_name="research_report.txt",
            mime="text/plain"
        )
