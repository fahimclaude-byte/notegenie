# 🧞 NoteGenie — Study Notes Manager with AI Assistance

**NoteGenie** is a Python web app that stores your study notes and uses AI to
make studying easier. For any note it can automatically:

- generate a **title**,
- write a short **summary**,
- extract the **key concepts**,
- create **tags**,
- generate a multiple-choice **quiz**, and
- **answer questions** about the note.

**Built with:** Python · Flask · SQLite · an LLM (AI) API · HTML/CSS

---

## 1. Files in this project

| File / folder | What it does |
|---------------|--------------|
| `app.py` | Main Flask web app — defines every page (route). |
| `database.py` | All SQLite code: create, read, update, delete, search. |
| `ai_helper.py` | All AI code: summary, concepts, tags, quiz, Q&A. |
| `config.py` | **Edit this** — your API key, provider URL, and model. |
| `seed.py` | Loads 3 sample notes so you can demo instantly. |
| `test_ai.py` | Checks your API key works before the demo. |
| `templates/` | HTML pages (home, note view, add/edit form). |
| `static/style.css` | The styling. |
| `requirements.txt` | Python packages to install. |
| `notes.db` | Created automatically on first run (your data). |

---

## 2. Setup — 4 steps

### Step 1 — Install Python packages
```bash
pip install -r requirements.txt
```

### Step 2 — Put in your AI key
Open `config.py` and fill in three things for your provider:
```python
API_KEY  = "your-real-key-here"
BASE_URL = "https://api.deepseek.com"   # see the table inside config.py
MODEL    = "deepseek-chat"
```
Works with **OpenAI, DeepSeek, Moonshot (Kimi), Zhipu (GLM)** — change only those 3 lines.

### Step 3 — Test the AI and load sample notes
```bash
python test_ai.py      # should print a real summary = your key works
python seed.py         # loads 3 example notes
```

### Step 4 — Run the website
```bash
python app.py
```
Open your browser at **http://127.0.0.1:5000**

---

## 3. Demo script for your exam (about 2 minutes)

Do these in order — it shows EVERY required feature:

1. **Home page** — point out the 3 sample notes and the search box.
2. **Search** — type "python" to show search works, then Clear.
3. **+ New Note** — paste any study text, **leave the title blank**, Save.
   → The AI writes a title automatically.
4. On the note page, click **Summarize**, then **Key Concepts**, then **Generate Tags**.
   → Each AI result appears and is saved.
5. Click **Make Quiz** → the AI creates 3 multiple-choice questions with answers.
6. In **Ask NoteGenie about this note**, type a question → the AI answers from the note.
7. Click **Edit**, change something, Save → shows update.
8. Click **Delete** on a note → shows delete. (CRUD complete.)

---

## 4. How it works (use this in your report)

- **Storage layer (`database.py`):** one SQLite table called `notes`. Functions
  do Create / Read / Update / Delete and keyword search.
- **Web layer (`app.py`):** Flask maps each URL to a Python function and renders
  HTML templates using Jinja2.
- **AI layer (`ai_helper.py`):** sends the note text to the LLM with a specific
  prompt for each task. For the quiz, the model is told to reply in **JSON** so
  Python can read the questions reliably. All API calls are wrapped in
  try/except so a wrong key shows a friendly message instead of crashing.

**Data flow:** user → Flask route → AI helper (LLM) and/or database → HTML page.

---

## 5. Marking checklist (what the assignment asked for)

- [x] Create, store, search, edit notes (CRUD) — `database.py`
- [x] AI auto-generates titles — blank-title on save
- [x] AI summaries — Summarize button
- [x] AI key-concept extraction — Key Concepts button
- [x] AI quiz generation — Make Quiz button
- [x] A working interface — Flask web app
- [x] Bonus: tags + ask-a-question feature

---

## 6. Optional extras to push the grade higher

- Save quizzes to the database so they can be re-taken.
- A "flashcards" mode built from the key concepts.
- Export a note + its summary to a `.txt` file.
- Folders/categories for notes.
- A small statistics page (notes per tag).
