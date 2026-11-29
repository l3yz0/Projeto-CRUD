"""Ponto de entrada: `python run.py` (dev) ou `gunicorn run:app` (produção)."""
from app import create_app

app = create_app()

if __name__ == "__main__":
    app.run(debug=True)
