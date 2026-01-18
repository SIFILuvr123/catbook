# 🐱 Cat-book

The internet's cosiest corner for sharing pictures of cats. Pinterest, but it's
all cats. Only cats.

Built for the SIFI **Secret Dogs Club** crew (don't tell the cat people).

## Features

- Pinterest-style masonry feed of cats
- 3 pages of pure feline content
- ✨ **AI Cat Captions** — auto-generates a caption for every uploaded cat using
  the Claude API

## Running locally

```bash
pip install -r requirements.txt
cp .env.example .env   # then fill in your keys
python app.py
```

Then open http://localhost:8000

## Environment

The AI caption feature needs a Claude API key. See `.env`.

## Stack

Flask + a sprinkle of cat magic. Deployed with Docker.
