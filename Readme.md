# AI Transaction Categorization Service

##  Overview

This project implements an AI-powered transaction categorization service using Django REST.

It takes transaction details and predicts the most appropriate category using LLMs, leveraging historical data and company context.

The system is designed with a model-agnostic architecture and supports fallback between multiple LLM providers.

It leverages a **model-agnostic architecture** with fallback support:

* Primary: Gemini
* Fallback: OpenAI

---##  PROMPT STRATEGY

The prompt includes:
- Historical transactions
- Chart of accounts
- Industry context

The model is instructed to:
- Return STRICT JSON
- Choose only from provided categories
- Provide a confidence score

##  Setup

```bash
pip install -r requirements.txt
```

Create a `.env` file in the root directory:

```
OPENAI_API_KEY=your_openai_key
GEMINI_API_KEY=your_gemini_key
```

---

##  Run Server

```bash
python manage.py runserver
```

Server will run at:

```
http://127.0.0.1:8000/
```

---

##  API Endpoint

```
POST /api/categorize/
```

### 🔹 How to Test

Option 1: DRF UI (Browser)

* Open: http://127.0.0.1:8000/api/categorize/
* Scroll down
* Select POST
* Paste JSON

Option 2: Postman (Recommended)

---

##  Sample Request

```json
{
  "description": "Uber ride to airport",
  "vendor": "Uber",
  "industry": "Tech",
  "categories": ["Travel", "Food"],
  "history": [
    {"desc": "Uber ride", "category": "Travel"}
  ]
}
```

---

##  Sample Response

```json
{
  "category": "Travel",
  "confidence": 0.9,
  "reasoning": "Transaction matches historical Uber rides categorized as travel"
}
```

---

##  Architecture

```
The system follows a layered architecture:

API Layer → Handles HTTP requests
Service Layer → Orchestrates categorization logic
Context Builder → Constructs structured prompt
LLM Layer → Handles model interaction (Gemini/OpenAI)
Response Formatter → Ensures deterministic JSON output


API Layer → Service Layer → Context Builder → LLM → Response Formatter
```

### Key Features:

* Model-agnostic LLM abstraction
* Fallback mechanism (Gemini → OpenAI)
* Deterministic structured JSON output
* Confidence normalization
* No database dependency

---

##  Error Handling
The system uses a fallback mechanism:

1. Gemini (primary - cost efficient)
2. OpenAI (fallback)
3. Graceful failure response

This ensures reliability and avoids vendor lock-in.



---

##  Notes

* Temperature set to 0 for deterministic output
* No training, no vector DB used (as per scope)
* Config-driven and modular design
