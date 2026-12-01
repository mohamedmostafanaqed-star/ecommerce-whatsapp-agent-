# WhatsApp E-Commerce AI Agent

An AI-powered WhatsApp shopping assistant built with **Python 3.14**, **FastAPI**, **SQLAlchemy (SQLite)**, **Google GenAI (`google-genai`)**, and **Neonize (`neonize` v0.12.4)**. Customers can browse categories and products, check stock availability, and add items to their cart directly through WhatsApp messages.

---

## Features

- **Conversational Shopping Agent:** Powered by `google-genai` (`gemini-3.5-flash-lite` / `gemini-3.8-flash`) with tool-calling capabilities to query categories, search products, check stock, and manage cart items.
- **FastAPI Backend & Swagger UI:** RESTful backend with interactive API documentation at `/docs` for seeding and managing categories, products, and shopping carts.
- **WhatsApp Integration via Neonize:** Connects to WhatsApp using a local session database (`whatsapp_session.sqlite3`), supports automatic reconnection, and handles both standard JIDs (`s.whatsapp.net`) and WhatsApp Linked IDs (`lid`).
- **Session & Error Diagnostics:** Built-in console logging (`[RAW]`, `[Incoming]`, `[Reply]`, `[Error]`) to inspect message routing and model responses.

---

## Tech Stack

- **Runtime:** Python 3.14 (Windows virtual environment `.venv`)
- **Backend API:** FastAPI + Uvicorn
- **Database & ORM:** SQLAlchemy with SQLite
- **LLM SDK:** `google-genai`
- **WhatsApp Client:** `neonize` (`0.12.4`)

---

## Project Structure

```text
ecommerce-whatsapp-agent/
├── backend/
│   ├── main.py                  # FastAPI application and endpoints
│   └── ...                      # Models, schemas, database session, routers
├── agent.py                     # Gemini AI agent logic and backend tool definitions
├── whatsapp_bot.py              # Neonize WhatsApp client, event handlers, and diagnostics
├── whatsapp_session.sqlite3     # Local WhatsApp session storage (auto-generated)
└── README.md