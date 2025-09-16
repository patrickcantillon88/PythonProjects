from flask import Flask, render_template, request
import requests

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/search", methods=["GET", "POST"])
def search():
    if request.method == "POST":
        author = request.form.get("author")
        url = f"https://openlibrary.org/search/authors.json?q={author}"
        res = requests.get(url)
        data = res.json() if res.status_code == 200 else {"error": "Author not found"}
        return render_template("search.html", author=author, results=data)
    return render_template("search.html", author=None, results=None)
