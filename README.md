# Job Application Tracker

A small full stack web app to record job applications and follow their status.

**Stack:** Python, Flask, SQLite, HTML, CSS

## Features
- Add, update and delete applications
- Filter by status
- Data saved in a SQLite database

## Run it
    python -m venv .venv
    source .venv/bin/activate      # Windows: .venv\Scripts\activate
    pip install -r requirements.txt
    python app.py

Open http://127.0.0.1:5000

## Test it
    python -m pytest

This is a learning project for local use. It has no login or CSRF protection.
