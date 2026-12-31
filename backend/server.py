"""Punto de entrada compatible con el servidor WSGI de Railway."""
import os

from backend.app import app

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "5000")), debug=False)
