# AI Web Search Agent

A Python-based AI research assistant that searches the web for relevant information and uses Google's Gemini API to generate concise, informative answers.

## Features
- Web search using DDGS (Bing backend)
- AI-powered summarization with Gemini
- Source links included in responses
- Natural language question input

## Tech Stack
Python · Google Gemini API · DDGS

## How It Works
User Query → Web Search → Search Results → Gemini Analysis → Final Answer

## Setup
1. Install dependencies:
   ```bash
   pip install google-genai ddgs
   ```
2. Set your `GEMINI_API_KEY` environment variable.
3. Run:
   ```bash
   python agent.py
   ```

## Note
Requires a Gemini API key. API availability and usage limits may apply.
