# Multi-Agent AI Research Assistant

A production-grade multi-agent AI research pipeline built with LangChain, OpenAI, and Tavily.

## What It Does
- Enter any research question
- 4 specialised AI agents work in sequence
- Agent 1: Searches the web via Tavily API
- Agent 2: Summarises all sources
- Agent 3: Analyses themes, conflicts, and gaps
- Agent 4: Writes a structured professional report
- Download the final report as a text file

## Tech Stack
- Python, LangChain, OpenAI API, Tavily Search API, Streamlit
- LangChain Expression Language (LCEL) for agent chaining

## How To Run
1. pip install streamlit openai langchain langchain-openai langchain-community langchain-core tavily-python
2. export OPENAI_API_KEY="your-key"
3. export TAVILY_API_KEY="your-key"
4. streamlit run app.py

## Architecture
Sequential multi-agent pipeline:
Search Agent -> Summariser Agent -> Analyst Agent -> Report Agent

## Author
Tom Thomson - MSc Computer Science (AI), University of Warwick
