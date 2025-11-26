from flask import Flask
import os

app = Flask(__name__)

@app.route("/")
def index():
    greeting = os.getenv("GREETING", "Hello")
    name = os.getenv("NAME", "World")
    extra = os.getenv("EXTRA", "No extra config.")
    return f"<h1>{greeting}, {name}!</h1><p>{extra}</p>"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
