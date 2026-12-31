"""Catálogo comercial, datos de atención y mapa de TV Play Chiloé."""

import os

SITE_NAME = "TV Play Chiloé"
WHATSAPP_URL = "https://wa.link/7zhdxz"
PAYMENT_PORTAL_URL = "https://crm.tvplaychiloe.cl/cliente/webpay"
CHANNEL_GUIDE_URL = "https://tele.tvplaychiloe.cl/"
# Leaflet is provider-agnostic. Keep the raster endpoint and attribution configurable
# so production can use a tile provider or self-hosted service with suitable capacity.
MAP_TILE_URL = os.getenv("MAP_TILE_URL", "https://tile.openstreetmap.org/{z}/{x}/{y}.png").strip()
MAP_TILE_ATTRIBUTION = os.getenv(
    "MAP_TILE_ATTRIBUTION",
    '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors',
).strip()
MAP_CENTER = {"lat": -42.50, "lon": -73.70}

_INTERNET_PAYMENTS = {
    300: "https://mpago.la/333HS5f",
    500: "https://mpago.la/2wh58CS",
    700: "https://mpago.la/2Z5tkdY",
}
_DUO_PAYMENTS = {
    300: "https://mpago.la/2ZkTSVz",
    500: "https://mpago.la/2sdTzgU",
    700: "https://mpago.la/1YYVJRW",
}


def _internet(speed: int, monthly_price: int, payment_url: str = "") -> dict:
    return {
        "service": "Internet hogar",
        "speed": f"{speed} MB",
        "price": monthly_price,
        "price_label": f"${monthly_price:,}".replace(",", "."),
        "features": ["Internet para el hogar"],
        "payment_url": payment_url,
    }


def _duo(speed: int, monthly_price: int, payment_url: str = "") -> dict:
    return {
        "service": "Dúo Pack · TV HD + Internet",
        "speed": f"{speed} MB + TV HD",
        "price": monthly_price,
        "price_label": f"${monthly_price:,}".replace(",", "."),
        "features": ["Internet para el hogar", "Televisión HD"],
        "payment_url": payment_url,
    }


_STANDARD_SPEEDS = (300, 500, 700)
_ACHAO_SPEEDS = (30, 50, 80)
LOCALITIES = [
    {
        "key": "dalcahue",
        "name": "Dalcahue",
        "map_lat": -42.379306,
        "map_lon": -73.647250,
        "map_source_url": "https://www.munidalcahue.cl/ciudad-de-dalcahue/",
        "internet": [_internet(speed, price, _INTERNET_PAYMENTS[speed]) for speed, price in zip(_STANDARD_SPEEDS, (17000, 20000, 24000))],
        "duo": [_duo(speed, price, _DUO_PAYMENTS[speed]) for speed, price in zip(_STANDARD_SPEEDS, (31000, 34000, 37000))],
    },
    {
        "key": "castro",
        "name": "Castro",
        "map_lat": -42.482375,
        "map_lon": -73.764292,
        "map_source_url": "https://www.openstreetmap.org/node/2972356933",
        "internet": [_internet(speed, price, _INTERNET_PAYMENTS[speed]) for speed, price in zip(_STANDARD_SPEEDS, (17000, 20000, 24000))],
        "duo": [_duo(speed, price, _DUO_PAYMENTS[speed]) for speed, price in zip(_STANDARD_SPEEDS, (31000, 34000, 37000))],
    },
    {
        "key": "achao",
        "name": "Achao",
        "map_lat": -42.471001,
        "map_lon": -73.488078,
        "map_source_url": "https://www.openstreetmap.org/node/214190657",
        "internet": [_internet(speed, price) for speed, price in zip(_ACHAO_SPEEDS, (17000, 20000, 24000))],
        "duo": [_duo(speed, price) for speed, price in zip(_ACHAO_SPEEDS, (31000, 34000, 37000))],
    },
    {
        "key": "chonchi",
        "name": "Chonchi",
        "map_lat": -42.621940,
        "map_lon": -73.774170,
        "map_source_url": "https://www.openstreetmap.org/",
        "internet": [_internet(speed, price, _INTERNET_PAYMENTS[speed]) for speed, price in zip(_STANDARD_SPEEDS, (17000, 20000, 24000))],
        "duo": [_duo(speed, price, _DUO_PAYMENTS[speed]) for speed, price in zip(_STANDARD_SPEEDS, (31000, 34000, 37000))],
    },
]
TV_HD = {
    "service": "Televisión HD",
    "speed": "Servicio de televisión HD",
    "price": 17000,
    "price_label": "$17.000",
    "features": ["Televisión por cable HD"],
    "payment_url": "https://mpago.la/1RZr6gs",
}

CONTACT = {
    "email": "chiloecableltda@gmail.com",
    "phone_display": "65 264 1710",
    "phone_href": "+56652641710",
    "whatsapp_display": "+56 9 2757 9274",
    "whatsapp_number": "56927579274",
    "whatsapp_url": WHATSAPP_URL,
    "office_hours": "09:30 a 14:00",
    "offices": [
        {"key": "dalcahue", "locality": "Dalcahue", "address": "Av. Mocopulli 100", "full_address": "Av. Mocopulli 100, Dalcahue, Chiloé, Chile", "map_lat": -42.3737976, "map_lon": -73.6579802, "map_precision": "street", "maps_url": "https://maps.google.com/?q=Avenida+Mocopulli+100,+Dalcahue,+Chile"},
        {"key": "chonchi", "locality": "Chonchi", "address": "Centenario 121", "full_address": "Centenario 121, Chonchi, Chiloé, Chile", "map_lat": -42.6220020, "map_lon": -73.7722990, "map_precision": "address", "maps_url": "https://maps.google.com/?q=Centenario+121,+Chonchi,+Chile"},
        {"key": "achao", "locality": "Achao", "address": "Zañartu 26", "full_address": "Zañartu 26, Achao, Quinchao, Chiloé, Chile", "map_lat": -42.4719201, "map_lon": -73.4880186, "map_precision": "street", "maps_url": "https://maps.google.com/?q=Zanartu+26,+Achao,+Chile"},
    ],
}

HISTORY = [
    "TV Play Chiloé surge de la fusión con TV Nacimiento Ltda. en 1996 y se consolida como TV Cable Dalcahue.",
    "Desde la zona de la Octava Región, sus servicios se expandieron a Los Ángeles, Yumbel, Yungay, Bulnes y Nacimiento. La fusión marcó el inicio de su trayectoria ofreciendo televisión e Internet en áreas rurales.",
    "La visión de llevar conectividad a lugares con acceso insuficiente impulsó su transformación en TV Play Chiloé y la ampliación de sus servicios en comunidades de Chiloé.",
]
BENEFITS = [
    {"icon": "⌁", "title": "Conectividad confiable", "description": "Internet y televisión para acompañar a los hogares, incluidos sectores apartados."},
    {"icon": "⌖", "title": "Acceso en lugares remotos", "description": "Conectividad para comunidades rurales de Chiloé."},
    {"icon": "✳", "title": "Transformación digital", "description": "Acceso a herramientas digitales, educativas y profesionales."},
]
CHANNEL_CATEGORIES = ["Todos los canales", "Nacionales", "Chiloé", "Cine y series", "Infantil", "Deportes", "Música"]
