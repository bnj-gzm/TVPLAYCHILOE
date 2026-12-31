# TV Play Chiloé

- Backend: Python + Flask. Mantén las plantillas en `frontend/templates/` y los recursos en `frontend/static/`.
- No agregues precios, velocidades, canales, cobertura por dirección ni datos corporativos sin confirmación.
- Centraliza el catálogo y los contactos en `backend/src/config.py` y variables de entorno.
- Conserva las rutas y los comandos de Railway documentados en `railway.toml` y `railway.json`.
- Para verificar rutas y recursos: `python -m unittest discover -s tests -v`.
