from flask import Flask
app = Flask(__name__)


@app.route("/")
def home():
    return {"message": "Welcome to ClassDesk API"}

@app.route("/info")
def info():
    return {"name": "Patrick", "role": "Student"}

if __name__ == "__main__":
    app.run(debug=True)
