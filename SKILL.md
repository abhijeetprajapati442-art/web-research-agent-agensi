---

name: web-research-agent
description: Conducts conversational web research using Google Gemini function calling and SerpAPI. Helps answer questions requiring current information, searches the web when needed, and maintains context for follow-up questions.

Web Research Agent

Purpose

This skill provides instructions for conducting web research using a Python-based AI agent powered by Google Gemini and SerpAPI.

Capabilities

- Understand user questions and identify when external research is needed.
- Use Google Gemini function calling to decide when to invoke web search.
- Retrieve relevant Google search results through SerpAPI.
- Answer questions using retrieved information.
- Maintain conversational context for follow-up questions.
- Handle temporary API errors with retry logic.

Requirements

The original implementation requires:

- Python 3
- Google Gemini API key
- SerpAPI API key
- "google-genai"
- "serpapi"
- "python-dotenv"

Setup

1. Clone or download the original Python project.

2. Install the required dependencies:
   
   "pip install google-genai serpapi python-dotenv"

3. Create a ".env" file containing:
   
   "GEMINI_API_KEY=your_gemini_api_key"
   
   "SERPAPI_KEY=your_serpapi_api_key"

4. Run the application:
   
   "python AI_Agent.py"

Usage

Ask the agent questions that may require current web information.

Examples:

- What are the latest developments in artificial intelligence?
- Find current information about a technology.
- Compare recent developments in two different fields.
- Ask follow-up questions about previously retrieved information.

Important Notes

- The agent requires valid API credentials.
- API usage may incur charges depending on the provider's pricing and usage limits.
- Search results should be evaluated for relevance and reliability.
- The agent should not invent sources or claim that information was verified when it was not.
- Never expose API keys or commit ".env" files to public repositories.

Original Project

GitHub: https://github.com/abhijeetprajapati442-art/Web-search-LLM-agent

Original implementation by Abhijeet Prajapati.
