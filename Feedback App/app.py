from flask import Flask, request, render_template, make_response

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("form.html")

@app.route("/submit", methods=["POST"])
def submit_feedback():
    name = request.form.get("name")
    feedback = request.form.get("feedback")

    response_text = f"<h1>Thanks, {name}!</h1><p>Your feedback: {feedback}</p>"
    
    response = make_response(response_text)
    response.set_cookie("user", name)
    return response

@app.route("/greet")
def greet_user():
    user = request.cookies.get("user", "Guest")
    return f"<h2>Welcome back, {user}!</h2>"
