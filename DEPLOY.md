# 🚀 Putting NoteGenie Online (Deployment Guide)

This guide makes your NoteGenie app live on the internet with a public URL,
for free, using **Render** (which allows the AI API calls your app needs).

---

## Why Render (and not PythonAnywhere free)?

Your app calls an external AI API. PythonAnywhere's FREE plan blocks outbound
internet to non-whitelisted sites, so the AI features would fail there.
Render's free plan allows outbound calls, so the AI works.

Two things to know about Render's free plan:
- The app **sleeps after ~15 min** of no visitors; the next visit takes
  ~30-50 seconds to wake up. Open it a minute before your demo.
- The `notes.db` file **resets** when the app restarts. Fine for a demo
  (run nothing, or it stays empty until you add notes). Mention this as a
  "known limitation" in your report.

---

## Step 1 — Files are ready
This project already includes what Render needs:
- `requirements.txt`  (now includes **gunicorn**, the production server)
- `Procfile`          (tells Render to start with `gunicorn app:app`)
- `config.py`         (reads the key from the `AI_API_KEY` environment variable)

You do NOT put your real API key in the code. You set it as a secret on Render.

---

## Step 2 — Put the project on GitHub
1. Create a free account at https://github.com
2. Click **New** to make a repository, e.g. `notegenie`
3. Upload all the project files (drag-and-drop works on the web page).
   ⚠️ Leave `config.py` with the placeholder key — do not commit a real key.

---

## Step 3 — Deploy on Render
1. Sign up free at https://render.com (you can log in with GitHub)
2. Click **New +**  →  **Web Service**
3. Connect your GitHub and pick the `notegenie` repository
4. Fill in:
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn app:app`
   - **Instance Type:** Free
5. Open the **Environment** section and add a variable:
   - **Key:** `AI_API_KEY`
   - **Value:** your real AI provider key
   (If your provider is NOT DeepSeek, also edit BASE_URL and MODEL in
    config.py before pushing to GitHub.)
6. Click **Create Web Service** and wait a few minutes.

Render gives you a public URL like:  **https://notegenie.onrender.com**

---

## Step 4 — Test it
- Open your public URL.
- Add a note and click **Summarize** / **Make Quiz** to confirm the AI works.
- If the AI shows an error, double-check the `AI_API_KEY` value on Render.

Done — your project is online! 🎉

---

## Alternative hosts (if you prefer)
- **Railway** (railway.app) — similar to Render, also allows AI calls.
- **PythonAnywhere** — easiest UI, but only good here if you upgrade to a
  paid plan (free plan blocks the AI API).
