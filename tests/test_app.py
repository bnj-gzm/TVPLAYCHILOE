import unittest

from backend.app import app
from backend.src.config import CONTACT, LOCALITIES, MAP_TILE_ATTRIBUTION, MAP_TILE_URL, TV_HD


class SiteRoutesTest(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_public_routes_render(self):
        for path in ("/", "/planes", "/television", "/cobertura", "/nosotros", "/contacto"):
            with self.subTest(path=path):
                response = self.client.get(path)
                self.assertEqual(response.status_code, 200)
                self.assertIn(b"TV Play Chilo", response.data)
                response.close()

    def test_coverage_rejects_unlisted_locality(self):
        response = self.client.post("/cobertura", data={"localidad": "Inventada"})
        self.assertEqual(response.status_code, 200)
        self.assertNotIn(b"Localidad seleccionada: Inventada", response.data)

    def test_static_assets_are_served(self):
        for path in ("/static/css/main.css", "/static/js/navigation.js", "/static/js/coverage.js", "/static/img/palafitos-castro.jpg"):
            with self.subTest(path=path):
                response = self.client.get(path)
                self.assertEqual(response.status_code, 200)
                response.get_data()
                response.close()

    def test_health_route(self):
        response = self.client.get("/health")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json(), {"status": "ok"})

    def test_locality_catalog_keeps_achao_units_and_prices(self):
        by_name = {locality["name"]: locality for locality in LOCALITIES}
        self.assertEqual([plan["speed"] for plan in by_name["Achao"]["internet"]], ["30 MB", "50 MB", "80 MB"])
        self.assertEqual([plan["price"] for plan in by_name["Achao"]["internet"]], [17000, 20000, 24000])
        self.assertEqual([plan["price"] for plan in by_name["Achao"]["duo"]], [31000, 34000, 37000])
        for name in ("Dalcahue", "Castro", "Chonchi"):
            self.assertEqual([plan["speed"] for plan in by_name[name]["internet"]], ["300 MB", "500 MB", "700 MB"])
            self.assertEqual([plan["price"] for plan in by_name[name]["duo"]], [31000, 34000, 37000])
        self.assertEqual(TV_HD["price"], 17000)

    def test_official_purchase_and_channel_links_render(self):
        response = self.client.get("/planes?localidad=achao")
        for url in (
            "https://wa.link/7zhdxz", "https://mpago.la/1RZr6gs",
            "https://mpago.la/333HS5f", "https://mpago.la/2wh58CS",
            "https://mpago.la/2Z5tkdY", "https://mpago.la/2ZkTSVz",
            "https://mpago.la/2sdTzgU", "https://mpago.la/1YYVJRW",
            "https://crm.tvplaychiloe.cl/cliente/webpay",
        ):
            self.assertIn(url.encode(), response.data)
        self.assertIn(b"30 MB", response.data)
        self.assertIn(b"80 MB + TV HD", response.data)
        television = self.client.get("/television")
        self.assertIn(b"https://tele.tvplaychiloe.cl/", television.data)
        for category in ("Todos los canales", "Nacionales", "Chiloé", "Cine y series", "Infantil", "Deportes", "Música"):
            self.assertIn(category.encode(), television.data)

    def test_contacts_offices_and_history_render(self):
        response = self.client.get("/contacto")
        for value in (CONTACT["email"], CONTACT["phone_display"], CONTACT["whatsapp_display"], "Av. Mocopulli 100", "Centenario 121", "Zañartu 26"):
            self.assertIn(value.encode(), response.data)
        self.assertNotIn(b"Oficina Castro", response.data)
        about = self.client.get("/nosotros")
        self.assertIn("TV Nacimiento Ltda.".encode(), about.data)
        self.assertIn(b"1996", about.data)

    def test_coverage_map_and_inquiry_are_rendered(self):
        response = self.client.get("/cobertura")
        for value in (
            b'data-map-tile-url="https://tile.openstreetmap.org/{z}/{x}/{y}.png"', b"data-map-tile-attribution=", b"data-map-localities=",
            b"data-map-offices=", b"data-map-center=", b"coverage-map", b"data-map-locality=\"castro\"", b"data-office-locality=\"dalcahue\"",
            b"data-coverage-inquiry", b"Direcci\xc3\xb3n o sector", b"sujeta a verificaci\xc3\xb3n t\xc3\xa9cnica",
            b"Av. Mocopulli 100", b"Centenario 121", "Zañartu 26".encode(),
        ):
            self.assertIn(value, response.data)
        self.assertNotIn(b"GOOGLE_MAPS_API_KEY", response.data)
        self.assertNotIn(b"data-google-maps-map-id", response.data)
        self.assertNotIn(b'data-office-locality="castro"', response.data)
        self.assertIn(b"56927579274", response.data)
        response.close()

    def test_leaflet_map_uses_configurable_osm_tiles_and_office_markers(self):
        with open("frontend/static/js/coverage.js", encoding="utf-8") as script:
            source = script.read()
        self.assertIn("window.L.map(mapNode", source)
        self.assertIn("window.L.tileLayer(tileUrl", source)
        self.assertIn("window.L.marker(position", source)
        self.assertIn("bindPopup(content", source)
        self.assertIn("office.maps_url", source)
        self.assertNotIn("maps.googleapis.com", source)
        self.assertNotIn("google.maps", source)
        self.assertEqual(MAP_TILE_URL, "https://tile.openstreetmap.org/{z}/{x}/{y}.png")
        self.assertIn("openstreetmap.org/copyright", MAP_TILE_ATTRIBUTION)

        response = self.client.get("/cobertura")
        self.assertIn(b"vendor/leaflet/leaflet.css", response.data)
        self.assertIn(b"vendor/leaflet/leaflet.js", response.data)
        with open("frontend/static/css/main.css", encoding="utf-8") as stylesheet:
            self.assertIn('content: "MAPA TERRITORIAL"', stylesheet.read())
        for marker_locality in ("Dalcahue", "Chonchi", "Achao"):
            self.assertIn(marker_locality.encode(), response.data)
        self.assertNotIn(b'"locality": "Castro"', response.data)


if __name__ == "__main__":
    unittest.main()
