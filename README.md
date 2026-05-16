# 🤖 FAQ Chatbot with NLP

A smart FAQ chatbot built with **Python**, **Flask**, and **NLTK** that understands natural language questions and returns the most relevant answer using **TF-IDF vectorization** and **Cosine Similarity**.

---

## 📸 Preview

```
┌─────────────────────────────────┐
│  🟢  FAQ Chatbot                │
├─────────────────────────────────┤
│                                 │
│  👋 Hi! Ask me anything from   │
│     the FAQ.                    │
│                                 │
│          how much are the fees? │
│                                 │
│  Fees can be paid online via    │
│  the college payment portal or  │
│  at the accounts office.        │
│  Matched: "How do I pay fees?"  │
│                                 │
├─────────────────────────────────┤
│  [ Type your question...] [Send]│
└─────────────────────────────────┘
```

---

## 📋 Table of Contents

- [Features](#-features)
- [Tech Stack](#-tech-stack)
- [Project Structure](#-project-structure)
- [How It Works](#-how-it-works)
- [Installation](#-installation)
- [Running the App](#-running-the-app)
- [File Breakdown](#-file-breakdown)
- [NLP Pipeline](#-nlp-pipeline)
- [API Reference](#-api-reference)
- [Customization](#-customization)
- [Known Limitations](#-known-limitations)

---

## ✨ Features

- 🧠 **NLP-powered matching** — uses NLTK for text preprocessing (tokenization, stopword removal, lemmatization)
- 📐 **Cosine Similarity** — TF-IDF vectors find the closest FAQ to any user question
- 💬 **Chat UI** — clean browser-based interface with message bubbles and typing indicator
- ⚡ **REST API** — simple `/chat` POST endpoint, easy to integrate anywhere
- 🔧 **Custom stopwords** — eliminates filler words like "much", "get", "tell" for better accuracy
- 📁 **Modular codebase** — NLP logic, FAQ data, and server are fully separated

---

## 🛠 Tech Stack

| Component | Technology |
|-----------|-----------|
| Language | Python 3.8+ |
| Web Framework | Flask |
| NLP Library | NLTK |
| Vectorization | scikit-learn (TF-IDF) |
| Similarity | scikit-learn (Cosine Similarity) |
| Frontend | HTML5 + CSS3 + Vanilla JavaScript |

---

## 📁 Project Structure

```
faq_chatbot/
│
├── app.py                  ← Flask server (routes & API)
├── faq_data.py             ← All FAQ question-answer pairs
├── nlp_engine.py           ← NLP preprocessing + matching logic
├── requirements.txt        ← Python dependencies
│
└── templates/
    └── index.html          ← Chat UI (served by Flask)
```

---

## ⚙️ How It Works

```
User types a question
        │
        ▼
┌───────────────────┐
│  Preprocessing    │  lowercase → tokenize → remove stopwords → lemmatize
└───────────────────┘
        │
        ▼
┌───────────────────┐
│  TF-IDF Transform │  convert cleaned text into a numerical vector
└───────────────────┘
        │
        ▼
┌───────────────────┐
│ Cosine Similarity │  compare against all pre-vectorized FAQ questions
└───────────────────┘
        │
        ▼
┌───────────────────┐
│   Best Match      │  return answer if similarity score ≥ threshold (0.1)
└───────────────────┘
        │
        ▼
   Chat UI displays the answer
```

---

## 🚀 Installation

### Step 1 — Clone or Download the Project

```bash
# If using git
git clone https://github.com/your-username/faq-chatbot.git
cd faq-chatbot

# Or just navigate into the project folder
cd faq_chatbot
```

### Step 2 — Create a Virtual Environment

```bash
python -m venv venv
```

### Step 3 — Activate the Virtual Environment

```bash
# Windows (CMD)
venv\Scripts\activate

# Mac / Linux
source venv/bin/activate
```

> ✅ You'll see `(venv)` at the start of your terminal prompt when it's active.

### Step 4 — Install Dependencies

```bash
pip install -r requirements.txt
```

`requirements.txt` contains:
```
flask
nltk
scikit-learn
```

### Step 5 — Download NLTK Data (One-time only)

```bash
python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords'); nltk.download('wordnet'); nltk.download('punkt_tab')"
```

Expected output:
```
[nltk_data] Downloading package punkt...        ✔
[nltk_data] Downloading package stopwords...    ✔
[nltk_data] Downloading package wordnet...      ✔
[nltk_data] Downloading package punkt_tab...    ✔
```

---

## ▶️ Running the App

```bash
python app.py
```

You should see:
```
 * Running on http://127.0.0.1:5000
 * Debug mode: on
```

Open your browser and go to:
```
http://127.0.0.1:5000
```

Start asking questions! 🎉

---

## 📄 File Breakdown

### `faq_data.py`
Stores all FAQ entries as a Python list of dictionaries. Each entry has a `question` and an `answer`.

```python
FAQ_DATA = [
    {
        "question": "What are the library hours?",
        "answer": "The library is open from 8:00 AM to 8:00 PM on all working days."
    },
    ...
]
```

> 💡 To improve accuracy, add **multiple phrasings** of the same question pointing to the same answer. The more varied the questions, the better the model matches.

---

### `nlp_engine.py`
The core NLP module. Handles:

- **Preprocessing** — cleans and normalizes raw text
- **TF-IDF fitting** — builds a vocabulary matrix from all FAQ questions at startup
- **Matching** — transforms a user query and finds the closest FAQ via cosine similarity

Key function:
```python
get_best_answer(user_query, threshold=0.1)
# Returns: { "answer": str, "matched_question": str, "score": float }
```

---

### `app.py`
The Flask web server with two routes:

| Route | Method | Description |
|-------|--------|-------------|
| `/` | GET | Serves the chat UI (`index.html`) |
| `/chat` | POST | Accepts a JSON message, returns the matched answer |

---

### `templates/index.html`
A self-contained chat interface built with HTML, CSS, and JavaScript.

- Sends user messages to `/chat` via `fetch()` (no page reload)
- Shows a **typing indicator** while waiting for a response
- Displays the **matched FAQ question** as a subtle hint below the answer
- Fully responsive — works on desktop and mobile browsers

---

## 🧪 NLP Pipeline

### Text Preprocessing Steps

Given input: `"How much FEES do I need to PAY???"`

| Step | Operation | Result |
|------|-----------|--------|
| 1 | Lowercase | `"how much fees do i need to pay???"` |
| 2 | Tokenize | `["how", "much", "fees", "do", "i", "need", "to", "pay", "?", "?", "?"]` |
| 3 | Remove punctuation | `["how", "much", "fees", "do", "i", "need", "to", "pay"]` |
| 4 | Remove stopwords | `["fees", "pay"]` (`how`, `much`, `do`, `i`, `need`, `to` removed) |
| 5 | Lemmatize | `["fee", "pay"]` |
| 6 | Rejoin | `"fee pay"` |

This clean string is then passed to TF-IDF for vectorization.

### Custom Stopwords

Standard NLTK stopwords miss common question-filler words. We add these manually:

```python
stop_words.update(["much", "many", "get", "make", "use", "need", "want", "know", "tell", "give"])
```

This prevents words like `"much"` from creating false similarity between unrelated questions.

### Cosine Similarity

```
similarity = cos(θ) = (A · B) / (||A|| × ||B||)
```

- `1.0` → exact match
- `0.5` → strong match
- `0.1` → weak but acceptable match (our threshold)
- `0.0` → completely unrelated → fallback message shown

---

## 📡 API Reference

### `POST /chat`

**Request:**
```json
{
  "message": "when is the library open"
}
```

**Response (match found):**
```json
{
  "answer": "The library is open from 8:00 AM to 8:00 PM on all working days.",
  "matched_question": "What are the library hours?",
  "score": 0.6843
}
```

**Response (no match):**
```json
{
  "answer": "Sorry, I couldn't find a relevant answer. Please try rephrasing your question.",
  "matched_question": null,
  "score": 0.0
}
```

**Test via cURL:**
```bash
curl -X POST http://127.0.0.1:5000/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "how do I pay fees"}'
```

---

## 🎨 Customization

### Change the FAQ Topic
Edit `faq_data.py` and replace the entries with your own Q&A pairs. Works for any domain — product support, hospital, library, e-commerce, etc.

### Adjust Match Sensitivity
In `nlp_engine.py`, change the threshold:

```python
# Lower = more lenient (matches even weak similarity)
# Higher = stricter (only confident matches returned)
get_best_answer(user_query, threshold=0.1)
```

| Threshold | Behavior |
|-----------|----------|
| `0.05` | Very lenient — almost always returns something |
| `0.1` | Balanced — recommended default |
| `0.3` | Strict — only high-confidence matches |

### Change the Fallback Message
In `nlp_engine.py`, edit the else block:

```python
return {
    "answer": "Sorry, I couldn't find a relevant answer. Please try rephrasing your question.",
    ...
}
```

### Change UI Colors
In `index.html`, the primary color is `#4f46e5` (indigo). Search and replace it with any hex color of your choice.

---

## ⚠️ Known Limitations

| Limitation | Explanation |
|-----------|-------------|
| No conversational memory | Each message is processed independently — the bot has no context of previous turns |
| Keyword-dependent | If the user's phrasing shares no keywords with any FAQ, no match is found |
| English only | NLTK stopwords and lemmatizer are configured for English |
| Static FAQ | FAQs are loaded once at startup — adding new ones requires a server restart |

---

## 👨‍💻 Author

**Krishna - https://github.com/kdboss01** — Chatbot for FAQs.

---

*Python · Flask · NLTK · scikit-learn · HTML/CSS/JS*
