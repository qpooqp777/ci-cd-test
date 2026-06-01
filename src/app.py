"""Simple web application for GitHub Actions demo."""

from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/health")
def health():
    """Health check endpoint."""
    return jsonify({"status": "healthy"})


@app.route("/")
def index():
    """Root endpoint."""
    return jsonify({"message": "Hello from myapp!", "version": "1.0.0"})


@app.route("/api/greet/<name>")
def greet(name):
    """Greeting endpoint."""
    return jsonify({"greeting": f"Hello, {name}!"})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
