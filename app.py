from flask import Flask, render_template, request, redirect
import mysql.connector

app = Flask(__name__)

def get_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="anushkapatil@0328",
        database="gym_management"
    )

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/members", methods=["GET", "POST"])
def members():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        phone = request.form["phone"]
        plan = request.form["plan"]

        db = get_db()
        cursor = db.cursor()

        cursor.execute(
            "INSERT INTO members (name, email, phone, membership_plan) VALUES (%s, %s, %s, %s)",
            (name, email, phone, plan)
        )

        db.commit()
        cursor.close()
        db.close()

        return redirect("/members")

    db = get_db()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM members")
    all_members = cursor.fetchall()

    cursor.close()
    db.close()

    return render_template("members.html", members=all_members)

if __name__ == "__main__":
    app.run(debug=True)