import os
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_community.tools.tavily_search import TavilySearchResults

os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY")
os.environ["TAVILY_API_KEY"] = os.getenv("TAVILY_API_KEY")

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.3)
search_tool = TavilySearchResults(max_results=5)

def search_agent(question):
    results = search_tool.invoke(question)
    formatted = ""
    for i, r in enumerate(results):
        formatted += f"\nSource {i+1}: {r['url']}\n{r['content']}\n"
    return formatted

def summariser_agent(question, search_results):
    prompt = ChatPromptTemplate.from_messages([
        ("system", """You are a research summariser.
You will be given raw search results about a topic.
Summarise the key information clearly and concisely.
Preserve important facts, numbers, dates, and quotes.
Organise by source."""),
        ("user", "Question: {question}\n\nSearch Results:\n{search_results}")
    ])
    chain = prompt | llm
    response = chain.invoke({"question": question, "search_results": search_results})
    return response.content

def analyst_agent(question, summary):
    prompt = ChatPromptTemplate.from_messages([
        ("system", """You are a critical research analyst.
Given a research summary, you must:
1. Identify the 3-5 key themes or findings
2. Note any conflicting information or debates
3. Identify what is still unknown or unclear
4. Rate the overall confidence of the findings: High, Medium, or Low
Be specific and critical."""),
        ("user", "Question: {question}\n\nSummary:\n{summary}")
    ])
    chain = prompt | llm
    response = chain.invoke({"question": question, "summary": summary})
    return response.content

def report_agent(question, summary, analysis):
    prompt = ChatPromptTemplate.from_messages([
        ("system", """You are a professional research report writer.
Write a structured, professional research report.
Use this exact structure:
# Executive Summary
(2-3 sentences summarising the key finding)

# Key Findings
(bullet points of the most important facts)

# Detailed Analysis
(thorough discussion of the topic)

# Areas of Uncertainty
(what is still unknown or debated)

# Conclusion
(final synthesis and implications)

Write in a professional tone suitable for a business audience."""),
        ("user", "Research Question: {question}\n\nSummary:\n{summary}\n\nAnalysis:\n{analysis}")
    ])
    chain = prompt | llm
    response = chain.invoke({"question": question, "summary": summary, "analysis": analysis})
    return response.content