Web Research Agent

An AI-powered web research agent built with Python, Google Gemini and SerpAPI. It uses function calling to search the web when external information is needed and maintains conversational context.

Features

- Google Gemini integration
- Function calling for web search
- Google Search results through SerpAPI
- Conversational context using Gemini chat sessions
- Search-result extraction and processing
- Terminal-based chat interface
- Loading animation and basic retry handling

Technologies

- Python
- Google GenAI SDK
- SerpAPI
- python-dotenv

Project Structure

web-research-agent-agensi/
│
├── AI_Agent.py
├── SKILL.md
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md

Requirements

- Python 3.10 or newer
- Gemini API key
- SerpAPI key

Installation

Clone the repository:

git clone https://github.com/abhijeetprajapati442-art/web-research-agent-agensi.git

Navigate into the project:

cd web-research-agent-agensi

Install dependencies:

pip install -r requirements.txt

Configuration

Create a ".env" file in the project directory using ".env.example" as a template.

Add your API credentials:

GEMINI_API_KEY=your_gemini_api_key
SERPAPI_KEY=your_serpapi_api_key

Never commit your actual ".env" file or expose API credentials.

Usage

Run the agent:

python AI_Agent.py

Start asking questions in the terminal. Type "exit" to end the session.

Original Project

This repository packages and documents the original implementation:

"Web Search LLM Agent" (https://github.com/abhijeetprajapati442-art/Web-search-LLM-agent)

Security

- Keep API keys private.
- Use ".env" for local credentials.
- Keep ".env" excluded from Git commits.

Author

Abhijeet Prajapati

"GitHub Profile" (https://github.com/abhijeetprajapati442-art)
