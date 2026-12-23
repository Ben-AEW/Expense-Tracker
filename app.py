from flask import Flask, render_template, url_for, request, redirect
import sqlite3 as sq
import base64
import io
import matplotlib.pyplot as plt

app = Flask(__name__)

@app.route("/")
def home():
    with sq.connect("records.db") as conn:
        conn.row_factory = sq.Row
        cursor = conn.cursor()
        
        cursor.execute("SELECT * FROM expense")
        rows = cursor.fetchall()
        
    return render_template("base.html", rows=rows)

@app.route("/add", methods=["POST"])
def addData():
    if request.method == "POST":
        category = request.form["category"]
        value = request.form["value"]
        
        with sq.connect("records.db") as conn:
            cursor = conn.cursor()
            
            cursor.execute("""
                INSERT INTO expense (date, category, value) VALUES (date('now'), ?, ?)
            """, (category, value))
    
    return redirect(url_for("home"))
        

# retrive ategories from db and add them to a pie chart displayed on the DOM


if __name__ == "__main__":
    app.run(debug=True)