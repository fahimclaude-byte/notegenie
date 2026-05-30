"""
app.py  --  NoteGenie main application
======================================
The Flask web app. It connects the database (database.py) and the AI
features (ai_helper.py) and serves the web pages.

Pages (routes):
  /                       home: list + search notes, show stats
  /note/new   (GET/POST)  create a new note
  /note/<id>              view one note + its AI features
  /note/<id>/edit         edit a note
  /note/<id>/delete       delete a note
  /note/<id>/ai/<action>  run an AI action: title / summary / concepts / tags
  /note/<id>/quiz         generate and show a quiz
  /note/<id>/ask          ask a question about the note

Run:   python app.py
Open:  http://127.0.0.1:5000
"""

from flask import Flask, render_template, request, redirect, url_for, flash
import database
import ai_helper

app = Flask(__name__)
app.secret_key = "notegenie-secret-key"  # used for flash messages

# Make sure the table exists before anything else.
database.init_db()


@app.route("/")
def index():
    """Home page: all notes (or search results) + a small stat."""
    query = request.args.get("q", "").strip()
    if query:
        notes = database.search_notes(query)
    else:
        notes = database.get_all_notes()
    total = database.count_notes()
    return render_template("index.html", notes=notes, query=query, total=total)


@app.route("/note/new", methods=["GET", "POST"])
def new_note():
    """Create a note. Blank title -> AI generates one."""
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        content = request.form.get("content", "").strip()

        if not content:
            flash("Note content cannot be empty.")
            return redirect(url_for("new_note"))

        if not title:
            title = ai_helper.generate_title(content)

        new_id = database.create_note(title=title, content=content)
        flash("Note created.")
        return redirect(url_for("view_note", note_id=new_id))

    return render_template("edit.html", note=None)


@app.route("/note/<int:note_id>")
def view_note(note_id):
    """Show a single note and its AI fields."""
    note = database.get_note(note_id)
    if note is None:
        flash("Note not found.")
        return redirect(url_for("index"))
    return render_template("note.html", note=note, quiz=None, answer=None)


@app.route("/note/<int:note_id>/edit", methods=["GET", "POST"])
def edit_note(note_id):
    """Edit a note's title and content."""
    note = database.get_note(note_id)
    if note is None:
        flash("Note not found.")
        return redirect(url_for("index"))

    if request.method == "POST":
        title = request.form.get("title", "").strip()
        content = request.form.get("content", "").strip()
        if not content:
            flash("Note content cannot be empty.")
            return redirect(url_for("edit_note", note_id=note_id))
        if not title:
            title = ai_helper.generate_title(content)
        database.update_note(note_id, title=title, content=content)
        flash("Note updated.")
        return redirect(url_for("view_note", note_id=note_id))

    return render_template("edit.html", note=note)


@app.route("/note/<int:note_id>/delete", methods=["POST"])
def remove_note(note_id):
    """Delete a note."""
    database.delete_note(note_id)
    flash("Note deleted.")
    return redirect(url_for("index"))


@app.route("/note/<int:note_id>/ai/<action>", methods=["POST"])
def run_ai(note_id, action):
    """Run one AI action and SAVE the result to the database."""
    note = database.get_note(note_id)
    if note is None:
        flash("Note not found.")
        return redirect(url_for("index"))

    content = note["content"]

    if action == "summary":
        result = ai_helper.generate_summary(content)
        database.update_note(note_id, title=None, content=None, summary=result)
        flash("Summary generated.")
    elif action == "concepts":
        result = ai_helper.extract_key_concepts(content)
        database.update_note(note_id, title=None, content=None, key_concepts=result)
        flash("Key concepts extracted.")
    elif action == "tags":
        result = ai_helper.generate_tags(content)
        database.update_note(note_id, title=None, content=None, tags=result)
        flash("Tags generated.")
    elif action == "title":
        result = ai_helper.generate_title(content)
        database.update_note(note_id, title=result, content=None)
        flash("Title generated.")
    else:
        flash("Unknown AI action.")

    return redirect(url_for("view_note", note_id=note_id))


@app.route("/note/<int:note_id>/quiz", methods=["POST"])
def make_quiz(note_id):
    """Generate a quiz and show it on the note page."""
    note = database.get_note(note_id)
    if note is None:
        flash("Note not found.")
        return redirect(url_for("index"))

    quiz = ai_helper.generate_quiz(note["content"], num_questions=3)
    if not quiz:
        flash("Could not generate a quiz. Check your API settings and try again.")
    return render_template("note.html", note=note, quiz=quiz, answer=None)


@app.route("/note/<int:note_id>/ask", methods=["POST"])
def ask_note(note_id):
    """Answer a user's question using only this note's content."""
    note = database.get_note(note_id)
    if note is None:
        flash("Note not found.")
        return redirect(url_for("index"))

    question = request.form.get("question", "").strip()
    answer = None
    if question:
        answer = ai_helper.answer_question(note["content"], question)
    return render_template("note.html", note=note, quiz=None, answer=answer)


if __name__ == "__main__":
    app.run(debug=True)
