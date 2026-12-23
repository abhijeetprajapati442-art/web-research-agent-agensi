import os
import time
import threading
import itertools

from google import genai
from google.genai import types
import serpapi
from dotenv import load_dotenv


# Load environment variables
load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
SERPAPI_KEY = os.getenv("SERPAPI_KEY")

if not GEMINI_API_KEY or not SERPAPI_KEY:
    raise ValueError(
        "Missing API keys. Check your .env file."
    )


# Initialize API clients
ai_client = genai.Client(api_key=GEMINI_API_KEY)
search_client = serpapi.Client(api_key=SERPAPI_KEY)


# Loading animation
def loading(stop_event):
    for dots in itertools.cycle(["", ".", "..", "..."]):
        if stop_event.is_set():
            break

        print(
            f"\rAgent is searching and thinking{dots:<3}",
            end="",
            flush=True
        )
        time.sleep(0.4)

    print("\r" + " " * 50 + "\r", end="", flush=True)


# Google Search tool
def google_search_tool(query: str) -> str:
    try:
        results = search_client.search({
            "q": query,
            "hl": "en",
            "gl": "us",
        })

        organic_results = results.get("organic_results", [])

        if not organic_results:
            return "No concrete web results found."

        search_output = []

        for result in organic_results[:3]:
            title = result.get("title", "No title")
            snippet = result.get("snippet", "No description")
            link = result.get("link", "")

            search_output.append(
                f"Title: {title}\n"
                f"Snippet: {snippet}\n"
                f"Link: {link}"
            )

        return "\n\n".join(search_output)

    except Exception as e:
        return f"Search error: {e}"


# Create Gemini chat session
chat = ai_client.chats.create(
    model="gemini-3.5-flash-lite",
    config=types.GenerateContentConfig(
        system_instruction=(
            "You are a helpful AI assistant with access to Google Search. "
            "Use the search tool for current events, real-time information, "
            "and factual questions you are uncertain about."
        ),
        tools=[google_search_tool]
    )
)


# Main chat loop
print("\nHey there! How can I help you? Type 'exit' to quit.")

while True:
    user_input = input("\nYou: ").strip()

    if user_input.lower() == "exit":
        print("Agent: Goodbye!")
        break

    if not user_input:
        continue

    stop = threading.Event()

    spinner = threading.Thread(
        target=loading,
        args=(stop,)
    )

    spinner.start()

    reply = None

    try:
        for attempt in range(3):
            try:
                response = chat.send_message(user_input)
                reply = response.text or "The model returned an empty response."
                break

            except Exception as e:
                if "503" in str(e) and attempt < 2:
                    time.sleep(2 * (attempt + 1))
                else:
                    reply = f"Error: {e}"
                    break

    finally:
        stop.set()
        spinner.join()

    print(f"\nAgent: {reply}")
