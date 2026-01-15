#!/usr/bin/env python3
"""Cat-book — a totally normal website for cat people. 🐱"""
from flask import Flask, render_template, jsonify

app = Flask(__name__)

CAPTIONS = [
    "om nom nom", "majestic loaf", "3am zoomies", "judging you",
    "if it fits i sits", "professional napper", "chaos gremlin",
]


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/caption", methods=["POST"])
def caption():
    return jsonify({"caption": CAPTIONS[0]})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
