# AI Transaction Categorization Service

##  Overview

This project is a backend-only AI-powered service that categorizes financial transactions using LLMs.

It leverages a **model-agnostic architecture** with fallback support:

* Primary: Gemini
* Fallback: OpenAI

---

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

* If Gemini fails → fallback to OpenAI
* If both fail → returns safe fallback response

---

##  Notes

* Temperature set to 0 for deterministic output
* No training, no vector DB used (as per scope)
* Config-driven and modular design
