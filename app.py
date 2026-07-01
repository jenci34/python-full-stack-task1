from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# Create database
def init_db():
    conn = sqlite3.connect("test123.db")
    cursor = conn.cursor()
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL
        )
    """)
    
    conn.commit()
    conn.close()

# Run database setup
init_db()

# Home page
@app.route("/")
def home():
    conn = sqlite3.connect("test123.db")
    cursor = conn.cursor()
    
    cursor.execute("SELECT * FROM users")
    users = cursor.fetchall()
    
    conn.close()
    return render_template("index.html", users=users)

# Add user
@app.route("/add", methods=["POST"])
def add_user():
    name = request.form["name"]
    email = request.form["email"]

    conn = sqlite3.connect("test123.db")
    cursor = conn.cursor()
    
    cursor.execute(
        "INSERT INTO users (name, email) VALUES (?, ?)",
        (name, email)
    )
    
    conn.commit()
    conn.close()

    return redirect("/")

# Run Flask
if __name__ == "__main__":
    app.run(debug=True)