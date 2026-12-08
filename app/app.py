from flask import Flask, jsonify
import os

app = Flask(__name__)

@app.route("/health")
def health():
    return jsonify(status="ok")

@app.route("/")
def index():
    return jsonify(message="Hello DevOps", version=os.getenv("APP_VERSION", "dev"))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
