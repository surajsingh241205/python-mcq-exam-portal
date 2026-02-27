"""
Python MCQ Exam Portal
======================
A simple Flask-based MCQ exam system for one student.
No database required — all data stored in session/memory.

Run:
    pip install flask
    python app.py
Then visit: http://127.0.0.1:5000
"""

from flask import Flask, render_template, request, redirect, url_for, session
import random
import os

# ─── App Setup ────────────────────────────────────────────────────────────────
app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "dev-secret")

# ─── Hardcoded Credentials ────────────────────────────────────────────────────
VALID_PASSWORD = "python123"

# ─── Question Bank (30 Questions from the PDF) ────────────────────────────────
QUESTIONS = [
    # Introduction to Programming
    {
        "id": 1,
        "question": "What is programming?",
        "options": [
            "A) Writing essays on computers",
            "B) Giving instructions to a computer",
            "C) Using the internet",
            "D) Designing websites only"
        ],
        "answer": "B"
    },
    {
        "id": 2,
        "question": "Which of the following is a programming language?",
        "options": ["A) Excel", "B) Google", "C) Python", "D) Wikipedia"],
        "answer": "C"
    },
    {
        "id": 3,
        "question": "What does an interpreter do?",
        "options": [
            "A) Converts high-level code into machine code line by line",
            "B) Translates human language",
            "C) Compiles all code at once",
            "D) Stores data permanently"
        ],
        "answer": "A"
    },
    {
        "id": 4,
        "question": "Which of the following is NOT a programming language?",
        "options": ["A) Java", "B) C++", "C) HTML", "D) Python"],
        "answer": "C"
    },
    {
        "id": 5,
        "question": "Programming helps to:",
        "options": [
            "A) Automate tasks",
            "B) Solve problems",
            "C) Build applications",
            "D) All of the above"
        ],
        "answer": "D"
    },
    # Installation
    {
        "id": 6,
        "question": "Which software is used to write Python code?",
        "options": ["A) Notepad only", "B) VS Code", "C) MS Word", "D) Paint"],
        "answer": "B"
    },
    {
        "id": 7,
        "question": "What command checks Python version in terminal?",
        "options": ["A) py version", "B) python --version", "C) check python", "D) version --python"],
        "answer": "B"
    },
    {
        "id": 8,
        "question": "Which extension is useful in VS Code for Python?",
        "options": ["A) Python Extension", "B) Java Debugger", "C) HTML Preview", "D) Git Lens"],
        "answer": "A"
    },
    {
        "id": 9,
        "question": "To run a Python file from terminal:",
        "options": ["A) run filename.py", "B) python filename.py", "C) start filename.py", "D) execute filename.py"],
        "answer": "B"
    },
    {
        "id": 10,
        "question": ".py files are used for:",
        "options": ["A) Images", "B) Videos", "C) Python programs", "D) Text documents"],
        "answer": "C"
    },
    # Variables & Data Types
    {
        "id": 11,
        "question": "Which is a valid variable name?",
        "options": ["A) 1name", "B) name_1", "C) name-1", "D) name 1"],
        "answer": "B"
    },
    {
        "id": 12,
        "question": "What is the data type of: 10?",
        "options": ["A) float", "B) int", "C) string", "D) bool"],
        "answer": "B"
    },
    {
        "id": 13,
        "question": 'What is the data type of: "Hello"?',
        "options": ["A) string", "B) int", "C) float", "D) list"],
        "answer": "A"
    },
    {
        "id": 14,
        "question": "What is the output type of: 3.14?",
        "options": ["A) int", "B) float", "C) string", "D) double"],
        "answer": "B"
    },
    {
        "id": 15,
        "question": "Which function checks data type?",
        "options": ["A) check()", "B) type()", "C) datatype()", "D) typeof()"],
        "answer": "B"
    },
    # Strings
    {
        "id": 16,
        "question": "Strings are written inside:",
        "options": ["A) Parentheses", "B) Quotes", "C) Brackets", "D) Curly braces"],
        "answer": "B"
    },
    {
        "id": 17,
        "question": 'What does len("Python") return?',
        "options": ["A) 5", "B) 6", "C) 7", "D) 4"],
        "answer": "B"
    },
    {
        "id": 18,
        "question": "Indexing in strings starts from:",
        "options": ["A) 0", "B) 1", "C) -1", "D) 2"],
        "answer": "A"
    },
    {
        "id": 19,
        "question": '"Hello" + "World" results in:',
        "options": ["A) Hello World", "B) HelloWorld", "C) Hello+World", "D) Error"],
        "answer": "B"
    },
    {
        "id": 20,
        "question": '"Python"[0] gives:',
        "options": ["A) P", "B) y", "C) n", "D) 0"],
        "answer": "A"
    },
    # Input & Output
    {
        "id": 21,
        "question": "Which function takes user input?",
        "options": ["A) get()", "B) input()", "C) read()", "D) fetch()"],
        "answer": "B"
    },
    {
        "id": 22,
        "question": "input() always returns data as:",
        "options": ["A) int", "B) float", "C) string", "D) bool"],
        "answer": "C"
    },
    {
        "id": 23,
        "question": "To convert input to integer:",
        "options": ["A) int(input())", "B) integer(input())", "C) convert(input())", "D) num(input())"],
        "answer": "A"
    },
    {
        "id": 24,
        "question": "print() is used for:",
        "options": ["A) Taking input", "B) Displaying output", "C) Saving files", "D) Calculations"],
        "answer": "B"
    },
    {
        "id": 25,
        "question": 'What is the issue here? age = input("Enter age: ")',
        "options": ["A) Syntax error", "B) It stores as string", "C) Nothing wrong", "D) Missing parenthesis"],
        "answer": "B"
    },
    # Comments & Operators
    {
        "id": 26,
        "question": "Single-line comment symbol in Python:",
        "options": ["A) //", "B) /* */", "C) #", "D) --"],
        "answer": "C"
    },
    {
        "id": 27,
        "question": "Which is an arithmetic operator?",
        "options": ["A) +", "B) ==", "C) and", "D) not"],
        "answer": "A"
    },
    {
        "id": 28,
        "question": "5 == 5 returns:",
        "options": ["A) True", "B) False", "C) 1", "D) Error"],
        "answer": "A"
    },
    {
        "id": 29,
        "question": "Logical AND operator in Python:",
        "options": ["A) &&", "B) and", "C) &", "D) AND"],
        "answer": "B"
    },
    {
        "id": 30,
        "question": "10 % 3 gives:",
        "options": ["A) 3", "B) 1", "C) 0", "D) 10"],
        "answer": "B"
    },
]

# ─── Routes ───────────────────────────────────────────────────────────────────

@app.route("/", methods=["GET", "POST"])
def login():
    """Login page — validates student name and hardcoded password."""
    error = None

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        password = request.form.get("password", "").strip()

        if not name:
            error = "Please enter your name."
        elif password != VALID_PASSWORD:
            error = "Incorrect password. Please try again."
        else:
            # Store student info in session
            session["student_name"] = name
            session["logged_in"] = True

            # Randomize question order and store the order in session
            shuffled = QUESTIONS.copy()
            random.shuffle(shuffled)
            session["question_order"] = [q["id"] for q in shuffled]

            return redirect(url_for("test"))

    return render_template("login.html", error=error)


@app.route("/test", methods=["GET"])
def test():
    """Test page — shows 30 randomized MCQs with a 15-minute countdown."""
    # Redirect to login if not authenticated
    if not session.get("logged_in"):
        return redirect(url_for("login"))

    # Redirect to result if already submitted
    if session.get("submitted"):
        return redirect(url_for("result"))

    # Build question list in the randomized order stored in session
    order = session.get("question_order", [q["id"] for q in QUESTIONS])
    id_to_q = {q["id"]: q for q in QUESTIONS}
    ordered_questions = [id_to_q[qid] for qid in order if qid in id_to_q]

    return render_template(
        "test.html",
        questions=ordered_questions,
        student_name=session["student_name"],
        total=len(ordered_questions)
    )


@app.route("/submit", methods=["POST"])
def submit():
    """Handles form submission — grades the test and stores results in session."""
    if not session.get("logged_in"):
        return redirect(url_for("login"))

    # Prevent double submission
    if session.get("submitted"):
        return redirect(url_for("result"))

    id_to_q = {q["id"]: q for q in QUESTIONS}
    results = []
    correct_count = 0

    for q in QUESTIONS:
        qid = str(q["id"])
        student_answer = request.form.get(f"q{qid}", None)  # None = unanswered
        correct = q["answer"]
        is_correct = student_answer == correct

        if is_correct:
            correct_count += 1

        results.append({
            "id": q["id"],
            "question": q["question"],
            "options": q["options"],
            "correct": correct,
            "student_answer": student_answer,
            "is_correct": is_correct,
        })

    wrong_count = len(QUESTIONS) - correct_count
    percentage = round((correct_count / len(QUESTIONS)) * 100, 1)

    # Improvement message based on score
    if percentage >= 90:
        suggestion = "🌟 Outstanding! You have an excellent grasp of Python basics. Keep pushing forward!"
    elif percentage >= 75:
        suggestion = "👍 Great work! A few more practice sessions and you'll master it all."
    elif percentage >= 50:
        suggestion = "📚 Good effort! Review the topics you missed and try again — you're getting there!"
    else:
        suggestion = "💪 Don't give up! Go back to the basics, practice daily, and you'll improve a lot."

    # Store results in session
    session["submitted"] = True
    session["results"] = results
    session["correct_count"] = correct_count
    session["wrong_count"] = wrong_count
    session["percentage"] = percentage
    session["suggestion"] = suggestion

    return redirect(url_for("result"))


@app.route("/result")
def result():
    """Result page — shows score, per-question feedback, and suggestion."""
    if not session.get("logged_in") or not session.get("submitted"):
        return redirect(url_for("login"))

    return render_template(
        "result.html",
        student_name=session["student_name"],
        total=len(QUESTIONS),
        correct=session["correct_count"],
        wrong=session["wrong_count"],
        percentage=session["percentage"],
        suggestion=session["suggestion"],
        results=session["results"],
    )


@app.route("/logout")
def logout():
    """Clears session and redirects to login."""
    session.clear()
    return redirect(url_for("login"))


# ─── Run ──────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    app.run(debug=True)
