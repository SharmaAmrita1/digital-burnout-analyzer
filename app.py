from flask import Flask, render_template, request, redirect, session, url_for
import mysql.connector

app = Flask(__name__)
app.secret_key = "final_burnout_project"

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Amri@1234",
    database="burnout_db"
)

cursor = db.cursor(dictionary=True)

def calculate_burnout(screen_time, night_usage, social_time, sleep_hours):
    score = 0

    score += 30 if screen_time > 6 else 20 if screen_time > 4 else 10
    if night_usage == "yes":
        score += 25
    score += 25 if social_time > 3 else 15 if social_time > 2 else 5
    score += 20 if sleep_hours < 6 else 10 if sleep_hours < 7 else 5

    if score <= 40:
        level = "Low"
        advice = "Your digital usage is healthy."
    elif score <= 70:
        level = "Medium"
        advice = "Reduce screen time and avoid late-night usage."
    else:
        level = "High"
        advice = "High burnout risk. Take breaks and focus on offline activities."

    return score, level, advice


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        cursor.execute("SELECT * FROM users WHERE email=%s AND password=%s", (email, password))
        user = cursor.fetchone()

        if user:
            session["user_id"] = user["id"]
            return redirect(url_for("index"))

    return render_template("login.html")


@app.route("/", methods=["GET", "POST"])
def index():
    if "user_id" not in session:
        return redirect(url_for("login"))

    if request.method == "POST":
        screen_time = float(request.form["screen_time"])
        night_usage = request.form["night_usage"]
        social_time = float(request.form["social_time"])
        sleep_hours = float(request.form["sleep_hours"])

        score, level, advice = calculate_burnout(
            screen_time, night_usage, social_time, sleep_hours
        )

        cursor.execute("""
            INSERT INTO history (user_id, screen_time, social_time, sleep_hours, burnout_score, risk_level)
            VALUES (%s, %s, %s, %s, %s, %s)
        """, (session["user_id"], screen_time, social_time, sleep_hours, score, level))
        db.commit()

        return render_template("result.html", score=score, level=level, advice=advice)

    return render_template("index.html")


@app.route("/history")
def history():
    if "user_id" not in session:
        return redirect(url_for("login"))

    cursor.execute("SELECT * FROM history WHERE user_id=%s ORDER BY created_at DESC", (session["user_id"],))
    records = cursor.fetchall()

    return render_template("history.html", records=records)


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


if __name__ == "__main__":
    app.run(debug=True)
