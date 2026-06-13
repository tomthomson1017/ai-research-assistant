from agents import search_agent, summariser_agent, analyst_agent, report_agent

def run_research_pipeline(question, progress_callback=None):
    results = {}

    if progress_callback:
        progress_callback("🔍 Agent 1: Searching the web...")
    search_results = search_agent(question)
    results["search"] = search_results

    if progress_callback:
        progress_callback("📖 Agent 2: Summarising sources...")
    summary = summariser_agent(question, search_results)
    results["summary"] = summary

    if progress_callback:
        progress_callback("🧠 Agent 3: Analysing findings...")
    analysis = analyst_agent(question, summary)
    results["analysis"] = analysis

    if progress_callback:
        progress_callback("✍️ Agent 4: Writing report...")
    report = report_agent(question, summary, analysis)
    results["report"] = report

    return results
