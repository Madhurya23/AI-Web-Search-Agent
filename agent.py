from google import genai
from google.genai import types
from ddgs import DDGS

# Connect to Gemini
client = genai.Client(
    http_options=types.HttpOptions(timeout=20000)
)

# Get question from user
question = input("What would you like to search for? ")

print("\nSearching the web...\n")

# Search the web
results = DDGS(timeout=15).text(
    question,
    max_results=5,
    backend="bing"
)

# Prepare search results
search_data = ""

for i, result in enumerate(results, start=1):
    search_data += f"""
Source {i}
Title: {result.get('title')}
Link: {result.get('href')}
Description: {result.get('body')}
"""

print("Search completed.")
print(search_data)
print("Asking Gemini to analyze the results...\n")

# Send question and search results to Gemini
prompt = f"""
You are an AI web research assistant.

The user asked: {question}

Here are the web search results:
{search_data}

Instructions:
- Answer the user's question using the search results.
- Explain the information clearly and naturally.
- Do not invent facts that are not supported by the results.
- Include relevant source links in your answer.
- If the results are insufficient, say so honestly.
"""

# Generate answer
response = client.models.generate_content(
    model="gemini-3.6-flash",
    contents=prompt
)

# Display final answer
print("=" * 60)
print("AI AGENT ANSWER")
print("=" * 60)
print(response.text)