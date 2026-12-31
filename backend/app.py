from datetime import date
import os

from flask import Flask, render_template, request

from backend.src.config import (
    BENEFITS,
    CHANNEL_CATEGORIES,
    CHANNEL_GUIDE_URL,
    CONTACT,
    HISTORY,
    LOCALITIES,
    MAP_CENTER,
    MAP_TILE_ATTRIBUTION,
    MAP_TILE_URL,
    PAYMENT_PORTAL_URL,
    SITE_NAME,
    TV_HD,
    WHATSAPP_URL,
)

app = Flask(
    __name__,
    template_folder="../frontend/templates",
    static_folder="../frontend/static",
    static_url_path="/static",
)
@app.context_processor
def shared_context():
    return {
        "site_name": SITE_NAME,
        "localities": LOCALITIES,
        "locality_names": [locality["name"] for locality in LOCALITIES],
        "tv_hd": TV_HD,
        "contact": CONTACT,
        "map_center": MAP_CENTER,
        "map_tile_url": MAP_TILE_URL,
        "map_tile_attribution": MAP_TILE_ATTRIBUTION,
        "benefits": BENEFITS,
        "history": HISTORY,
        "channel_categories": CHANNEL_CATEGORIES,
        "channel_guide_url": CHANNEL_GUIDE_URL,
        "payment_portal_url": PAYMENT_PORTAL_URL,
        "whatsapp_url": WHATSAPP_URL,
        "current_year": date.today().year,
    }


@app.get("/")
def index():
    return render_template("index.html", title="Internet y televisión en Chiloé", page="home", selected_locality="dalcahue")


@app.get("/planes")
def plans():
    valid_keys = {locality["key"] for locality in LOCALITIES}
    selected_locality = request.args.get("localidad", "dalcahue")
    if selected_locality not in valid_keys:
        selected_locality = "dalcahue"
    return render_template("plans.html", title="Planes de Internet y televisión", page="planes", selected_locality=selected_locality)


@app.get("/television")
def television():
    return render_template("television.html", title="Televisión", page="television")


@app.route("/cobertura", methods=["GET", "POST"])
def coverage():
    locality = request.form.get("localidad", "").strip() if request.method == "POST" else ""
    if locality not in {item["name"] for item in LOCALITIES}:
        locality = ""
    return render_template(
        "coverage.html", title="Consulta de cobertura", page="cobertura",
        selected_locality=locality, submitted=request.method == "POST",
    )


@app.get("/nosotros")
def about():
    return render_template("about.html", title="Nosotros", page="nosotros")


@app.get("/contacto")
def contact():
    return render_template("contact.html", title="Ayuda y contacto", page="contacto")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.errorhandler(404)
def not_found(_error):
    return render_template("404.html", title="Página no encontrada", page=""), 404


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "5000")), debug=False)
