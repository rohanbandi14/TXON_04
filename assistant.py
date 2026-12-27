
import os
import re

from groq import Groq
from dotenv import load_dotenv

from utilities import (
    calculator,
    weather_lookup,
    get_utility_status,
    WEATHER_DATA
)


# Load environment variables
load_dotenv()

API_KEY = os.getenv("GROQ_API_KEY")

if not API_KEY:
    raise ValueError(
        "GROQ_API_KEY not found. Please check your .env file."
    )


# Initialize Groq client
client = Groq(api_key=API_KEY)

MODEL = "openai/gpt-oss-120b"


# System instructions for the AI assistant
SYSTEM_PROMPT = """
You are a friendly and helpful AI assistant.

Your responsibilities:
1. Answer general questions clearly.
2. Remember information shared earlier in the conversation.
3. Maintain conversational context.
4. Be polite and concise.
5. Never pretend to have performed calculations or checked live weather.
6. Weather information is provided by a separate mock weather utility.
"""


def detect_calculation(message):
    """
    Detect mathematical expressions in user messages.
    Supports +, -, *, /, %, ** and ^.
    """

    message = message.lower().strip()

    prefixes = [
        "calculate",
        "compute",
        "solve",
        "what is",
        "what's",
        "find"
    ]

    for prefix in prefixes:
        if message.startswith(prefix):
            message = message[len(prefix):].strip()

    message = message.rstrip("?.!")

    # Check for a mathematical expression
    pattern = r"\d+(?:\.\d+)?\s*(?:\*\*|[+\-*/%^])\s*-?\d+(?:\.\d+)?"

    match = re.search(pattern, message)

    if match:
        expression = match.group(0).replace("^", "**")
        return expression

    return None


def detect_weather(message):
    """
    Detect weather-related questions and extract the city.
    Recognizes cities present in WEATHER_DATA.
    """

    message_lower = message.lower().strip()

    weather_keywords = [
        "weather",
        "temperature",
        "forecast",
        "climate"
    ]

    if not any(word in message_lower for word in weather_keywords):
        return None

    # Match known cities, including names containing spaces
    cities = sorted(WEATHER_DATA.keys(), key=len, reverse=True)

    for city in cities:
        pattern = r"\b" + re.escape(city) + r"\b"

        if re.search(pattern, message_lower):
            return city

    # Extract an unknown city after "in", "for", or "at"
    match = re.search(
        r"\b(?:in|for|at)\s+([a-zA-Z][a-zA-Z\s'-]*?)"
        r"(?:\s+(?:today|tomorrow|now|please|currently)|[?.!,]|$)",
        message,
        re.IGNORECASE
    )

    if match:
        return match.group(1).strip()

    return ""


def get_response(message, history=None):
    """
    Process a user message and return:
    (response, source)
    """

    if history is None:
        history = []

    message = message.strip()

    if not message:
        return "Please enter a message.", "Error"

    # 1. Calculator utility
    expression = detect_calculation(message)

    if expression:
        print("[STATUS] Calculator utility called.")

        result = calculator(expression)

        return result, "Calculator"

    # 2. Weather utility
    city = detect_weather(message)

    if city is not None:
        print("[STATUS] Weather lookup utility called.")

        if not city:
            return (
                "Please mention a city name. "
                "For example: Weather in Hyderabad.",
                "Weather Lookup"
            )

        result = weather_lookup(city)

        return result, "Weather Lookup"

    # 3. General AI conversation using Groq
    print("[STATUS] Connecting to Groq AI...")

    try:
        messages = [
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            }
        ]

        # Include the last 10 conversation messages
        for item in history[-10:]:
            role = item.get("role")
            content = item.get("content")

            if role in ("user", "assistant") and content:
                messages.append({
                    "role": role,
                    "content": str(content)
                })

        # Add current user message
        messages.append({
            "role": "user",
            "content": message
        })

        response = client.chat.completions.create(
            model=MODEL,
            messages=messages,
            temperature=0.7,
            max_tokens=1024
        )

        answer = response.choices[0].message.content

        if not answer:
            answer = "I couldn't generate a response. Please try again."

        return answer.strip(), "Groq AI"

    except Exception as error:
        print(f"[ERROR] Groq API: {error}")

        return (
            "I'm having trouble connecting to the AI service. "
            "Please try again in a moment.",
            "Error"
        )
