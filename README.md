# Setup
==================

uv init

uv venv .venv

uv sync

source .venv/bin/activate

# Runing
===================

uvicorn backend:app --reload

streamlit run app.py
