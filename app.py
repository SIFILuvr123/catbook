#!/usr/bin/env python3
"""Cat-book — a totally normal website for cat people. 🐱"""
import os
import requests
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Claude API — powers the AI cat-caption feature.
# ⚠️ HISTORY NOTE (kasper): the real key used to live in .env, which got
#    committed by mistake and then removed a commit later. git never forgets,
#    so it's STILL recoverable from the history. TODO: actually rotate it!
CLAUDE_API_KEY = os.environ.get("CLAUDE_API_KEY")
CLAUDE_API_URL = "https://api.anthropic.com/v1/messages"

CAPTIONS_FALLBACK = [
    "om nom nom", "majestic loaf", "3am zoomies", "judging you",
    "if it fits i sits", "professional napper", "chaos gremlin",
]


def generate_caption(image_desc: str) -> str:
    """Ask Claude for a short, funny caption for a cat photo."""
    if not CLAUDE_API_KEY:
        # no key configured -> fall back to a canned caption
        return CAPTIONS_FALLBACK[len(image_desc) % len(CAPTIONS_FALLBACK)]
    resp = requests.post(
        CLAUDE_API_URL,
        headers={
            "x-api-key": CLAUDE_API_KEY,
            "anthropic-version": "2023-06-01",
            "content-type": "application/json",
        },
        json={
            "model": "claude-sonnet-4-6",
            "max_tokens": 32,
            "messages": [
                {"role": "user",
                 "content": f"Write a short, funny caption for this cat photo: {image_desc}"}
            ],
        },
        timeout=10,
    )
    return resp.json()["content"][0]["text"].strip()


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/caption", methods=["POST"])
def caption():
    desc = request.json.get("description", "a cat")
    return jsonify({"caption": generate_caption(desc)})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
