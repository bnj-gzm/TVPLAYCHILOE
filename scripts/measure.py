"""Mide el tiempo de respuesta de las rutas locales principales."""
from time import perf_counter
from urllib.error import URLError
from urllib.request import urlopen

BASE_URL = "http://127.0.0.1:5000"
ROUTES = ("/", "/planes", "/television", "/cobertura", "/nosotros", "/contacto", "/health")


def main() -> int:
    failed = False
    for route in ROUTES:
        started = perf_counter()
        try:
            with urlopen(BASE_URL + route, timeout=5) as response:
                status = response.status
                response.read(1)
        except URLError as error:
            print(f"{route:14} ERROR {error}")
            failed = True
            continue
        elapsed_ms = (perf_counter() - started) * 1000
        print(f"{route:14} {status} {elapsed_ms:.1f} ms")
        failed |= status >= 400
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
