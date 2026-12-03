import os
from flask import Flask

app = Flask(__name__)

API_KEY = os.getenv("API_KEY")

@app.route("/")
def home():
    return "Hello DevSecOps"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)  # nosec B104
