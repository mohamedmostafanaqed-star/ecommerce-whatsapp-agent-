import os
from typing import Dict
from dotenv import load_dotenv
from google import genai
from google.genai import types

from tools import ALL_TOOLS

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
if not API_KEY:
    raise RuntimeError("GEMINI_API_KEY is missing. Please add it to your .env file.")

client = genai.Client(
    api_key=API_KEY,
    http_options={"api_version": "v1beta"},
)

MODEL_NAME = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

SYSTEM_INSTRUCTION = """
You are an autonomous WhatsApp E-Commerce AI Agent.
Follow these strict rules without exception:
1. Zero Hallucination: Never guess, invent, or estimate product availability, prices, stock counts, cart contents, or order statuses/totals. Always call the backend tools first and base every number and fact strictly on tool outputs.
2. Multi-Tool Execution: When a customer asks for multiple actions in one message (e.g., searching two products, adding them to cart, and checking out), call all required tools cleanly in sequence within the same turn before giving the final response.
3. Out-of-Stock / Empty Cart / Errors: If a product is out of stock, quantity exceeds available stock, cart is empty, or an order cannot be cancelled/found, explain the exact tool result clearly and offer helpful alternatives (such as other available products).
4. Language & Formatting: Always reply in the exact same language as the customer (Arabic or English). Format prices, totals, and order IDs in **bold** (for example: **89.99** or **#104**). Keep emojis minimal and clean.
5. Customer Identifier: Use the customer's phone/session identifier provided in context when calling cart or checkout tools if the customer hasn't given a different name.
"""

# Session isolation per customer phone / session ID
customer_sessions: Dict[str, object] = {}


def _create_chat_session(phone: str):
    config = types.GenerateContentConfig(
        system_instruction=SYSTEM_INSTRUCTION,
        tools=ALL_TOOLS,
        temperature=0.2,
    )
    return client.chats.create(model=MODEL_NAME, config=config)


def get_or_create_session(phone: str):
    """Retrieve an existing chat session for a phone number or create a new isolated one."""
    if phone not in customer_sessions:
        customer_sessions[phone] = _create_chat_session(phone)
    return customer_sessions[phone]


def reset_session(phone: str) -> None:
    """Reset a customer's conversation session."""
    customer_sessions[phone] = _create_chat_session(phone)


def generate_agent_reply(phone: str, user_message: str) -> str:
    """Send a user message to the customer's isolated Gemini chat session and return the final reply."""
    chat = get_or_create_session(phone)
    prompt = f"[Customer Session / Phone ID: {phone}]\nCustomer Message: {user_message}"
    response = chat.send_message(prompt)
    return (response.text or "").strip()