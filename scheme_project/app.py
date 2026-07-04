import os
import re
import sqlite3
import pandas as pd
from flask import Flask, render_template, request, session, redirect, url_for
from werkzeug.security import generate_password_hash, check_password_hash

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
EXCEL_FILE = os.path.join(BASE_DIR, "scheme.xlsx")
DB_FILE = os.path.join(BASE_DIR, "users.db")

app = Flask(__name__)
app.secret_key = "scheme_secret_key_2024"

# ── DATABASE SETUP ──
def get_db():
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with get_db() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                email TEXT NOT NULL,
                password TEXT NOT NULL
            )
        """)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS favorites (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL,
                scheme_name TEXT NOT NULL,
                UNIQUE(username, scheme_name)
            )
        """)

init_db()

# ── SCHEME LOGIC ──
def parse_income_limit(limit_str):
    if pd.isna(limit_str):
        return None
    limit_str = str(limit_str).lower()
    if "no fixed limit" in limit_str or "no income" in limit_str:
        return None
    match = re.search(r"<=\s*([\d\.]+)\s*lakh", limit_str)
    if match:
        return float(match.group(1)) * 100000
    return None

def score_scheme(scheme, age, gender, category, income):
    score = 0
    total = 0
    breakdown = []

    if age:
        total += 30
        try:
            a = int(age)
            min_age = int(scheme.get("Min Age", 0))
            max_age = int(scheme.get("Max Age", 100))
            if min_age <= a <= max_age:
                score += 30
                breakdown.append(("Age", True))
            else:
                return None, 0, []
        except:
            pass

    total += 30
    g = str(scheme.get("Gender", "")).lower()
    if gender and (g == gender.lower() or g == "m/f"):
        score += 30
        breakdown.append(("Gender", True))
    elif not gender:
        score += 30
        breakdown.append(("Gender", True))
    else:
        return None, 0, []

    total += 20
    cat = str(scheme.get("Category", "")).lower()
    if not category or cat == "all" or category.lower() in cat:
        score += 20
        breakdown.append(("Category", True))
    else:
        breakdown.append(("Category", False))

    total += 20
    limit = parse_income_limit(scheme.get("Income Limit"))
    if not income:
        score += 20
        breakdown.append(("Income", True))
    else:
        try:
            inc = float(income)
            if limit is None or inc <= limit:
                score += 20
                breakdown.append(("Income", True))
            else:
                breakdown.append(("Income", False))
        except:
            score += 20
            breakdown.append(("Income", True))

    pct = round((score / total) * 100) if total > 0 else 0
    return scheme, pct, breakdown

def filter_schemes(schemes, age, gender, category, income, interest):
    results = []
    for s in schemes:
        if interest and interest.lower() not in str(s.get("Interest", "")).lower():
            continue
        scheme, pct, breakdown = score_scheme(s, age, gender, category, income)
        if scheme is not None and pct > 0:
            s["score"] = pct
            s["breakdown"] = breakdown
            results.append(s)
    results.sort(key=lambda x: x["score"], reverse=True)
    return results

# ── ROUTES ──
@app.route("/")
def index():
    return redirect(url_for("login"))

@app.route("/register", methods=["GET", "POST"])
def register():
    error = None
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        email    = request.form.get("email", "").strip()
        password = request.form.get("password", "").strip()
        confirm  = request.form.get("confirm", "").strip()

        if not username or not email or not password:
            error = "All fields are required."
        elif password != confirm:
            error = "Passwords do not match."
        else:
            try:
                with get_db() as conn:
                    conn.execute(
                        "INSERT INTO users (username, email, password) VALUES (?, ?, ?)",
                        (username, email, generate_password_hash(password))
                    )
                return redirect(url_for("login"))
            except sqlite3.IntegrityError:
                error = "Username already exists."

    return render_template("register.html", error=error)

@app.route("/login", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "").strip()
        with get_db() as conn:
            user = conn.execute("SELECT * FROM users WHERE username = ?", (username,)).fetchone()
        if not user or not check_password_hash(user["password"], password):
            error = "Invalid username or password."
        else:
            session["username"] = username
            return redirect(url_for("profile"))
    return render_template("login.html", error=error)

@app.route("/profile", methods=["GET", "POST"])
def profile():
    if "username" not in session:
        return redirect(url_for("login"))
    error = None
    if request.method == "POST":
        age      = request.form.get("age", "").strip()
        gender   = request.form.get("gender", "").strip()
        category = request.form.get("category", "").strip()
        income   = request.form.get("income", "").strip()
        interest = request.form.get("interest", "").strip()
        if not age or not gender:
            error = "Age and Gender are required."
        else:
            session["profile"] = {
                "age": age, "gender": gender,
                "category": category, "income": income, "interest": interest
            }
            return redirect(url_for("results"))
    return render_template("profile.html", error=error, username=session["username"])

@app.route("/results", methods=["GET", "POST"])
def results():
    if "username" not in session or "profile" not in session:
        return redirect(url_for("login"))
    p = session["profile"]
    interest = request.form.get("interest", p.get("interest", "")).strip() if request.method == "POST" else p.get("interest", "")
    data = pd.read_excel(EXCEL_FILE)
    schemes = data.to_dict(orient="records")
    filtered = filter_schemes(schemes, p["age"], p["gender"], p["category"], p["income"], interest)
    with get_db() as conn:
        rows = conn.execute("SELECT scheme_name FROM favorites WHERE username = ?", (session["username"],)).fetchall()
    favorites = [r["scheme_name"] for r in rows]
    return render_template("results.html", schemes=filtered, username=session["username"], interest=interest, profile=p, favorites=favorites)

@app.route("/favorite/add", methods=["POST"])
def add_favorite():
    if "username" not in session:
        return redirect(url_for("login"))
    scheme_name = request.form.get("scheme_name")
    if scheme_name:
        with get_db() as conn:
            try:
                conn.execute("INSERT INTO favorites (username, scheme_name) VALUES (?, ?)", (session["username"], scheme_name))
            except sqlite3.IntegrityError:
                pass
    return redirect(request.referrer or url_for("results"))

@app.route("/favorite/remove", methods=["POST"])
def remove_favorite():
    if "username" not in session:
        return redirect(url_for("login"))
    scheme_name = request.form.get("scheme_name")
    with get_db() as conn:
        conn.execute("DELETE FROM favorites WHERE username = ? AND scheme_name = ?", (session["username"], scheme_name))
    return redirect(request.referrer or url_for("favorites"))

@app.route("/favorites")
def favorites():
    if "username" not in session:
        return redirect(url_for("login"))
    with get_db() as conn:
        rows = conn.execute("SELECT scheme_name FROM favorites WHERE username = ?", (session["username"],)).fetchall()
    fav_names = [r["scheme_name"] for r in rows]
    data = pd.read_excel(EXCEL_FILE)
    schemes = data.to_dict(orient="records")
    fav_schemes = [s for s in schemes if s["Scheme Name"] in fav_names]
    return render_template("favorites.html", schemes=fav_schemes, username=session["username"], favorites=fav_names)

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))

if __name__ == "__main__":
    app.run(debug=True)
