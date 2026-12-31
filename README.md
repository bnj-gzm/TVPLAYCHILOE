# TV Play Chiloé — Electric Violet

Sitio web Flask con plantillas Jinja, recursos estáticos locales y rutas para inicio, planes, televisión, cobertura, nosotros y contacto. El ZIP recibido era un starter Next.js sin backend Python ni configuración Railway; este proyecto implementa la estructura Python solicitada y conserva el starter original como `TVPLAYCHILOE-starter.zip`.

## Requisitos y ejecución local

- Python 3.11 o superior

En PowerShell, desde la raíz:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m backend.app
```

Abre `http://127.0.0.1:5000`. `.env.example` documenta variables de entorno; Flask no carga un archivo `.env` automáticamente, así que define esos valores en la terminal o en la configuración del editor.

## Rutas

- `/` inicio
- `/planes`
- `/television`
- `/cobertura` (mapa de localidades y oficinas, planes por localidad y consulta de factibilidad)
- `/nosotros`
- `/contacto`
- `/health` estado para Railway

## Datos comerciales y de atención

El catálogo de planes, precios, enlaces de pago, WhatsApp, portal de pagos, parrilla, historia, beneficios, correo, teléfono y oficinas está centralizado en `backend/src/config.py`. La disponibilidad de cobertura se confirma por dirección; las localidades son referencias y no garantizan servicio en todos sus sectores. Las velocidades conservan la unidad `MB` publicada por TV Play.

La experiencia de cobertura usa Leaflet (incluido localmente en `frontend/static/vendor/leaflet/`) y teselas raster de OpenStreetMap. Castro es una localidad de servicio y no una oficina. Los marcadores de Dalcahue y Achao son referencias de calle; Chonchi corresponde a una referencia de dirección. Los enlaces de indicaciones conservan su destino en Google Maps. La consulta de cobertura abre WhatsApp y no guarda datos en el sitio.

### Configurar el proveedor del mapa

El proveedor de teselas y su atribución se centralizan en `MAP_TILE_URL` y `MAP_TILE_ATTRIBUTION`. El valor de ejemplo usa `https://tile.openstreetmap.org/{z}/{x}/{y}.png`, con atribución a OpenStreetMap. El servidor estándar de teselas de OpenStreetMap es un servicio comunitario sujeto a su [política de uso](https://operations.osmfoundation.org/policies/tiles/); no ofrece un SLA ni debe tratarse como capacidad ilimitada para una web comercial. Antes de producción, evalúa el tráfico esperado y configura un proveedor OSM con condiciones/capacidad adecuadas o aloja tu propio servicio. Sustituye URL y atribución según la documentación y licencia de ese proveedor. Si su endpoint requiere credenciales, configura esas credenciales en el entorno siguiendo las instrucciones del proveedor y evita subir secretos al repositorio.

Flask lee estas variables al arrancar. Para cambiar el proveedor, define las dos variables en el entorno local o en Railway y reinicia/despliega la aplicación. No se requiere Google Maps API key ni Map ID para visualizar el mapa. Leaflet se distribuye bajo BSD-2-Clause; la atribución visible en el mapa corresponde al proveedor de datos/teselas.
## Railway

El ZIP original no contenía archivos Railway. Se añadieron `railway.toml` y `railway.json` para usar Nixpacks, instalar `requirements.txt`, iniciar Gunicorn y consultar `/health`. Configura los contactos confirmados en Variables del servicio antes de producción. Verifica que el proyecto Railway apunte a esta raíz.

## Fotografía

`frontend/static/img/palafitos-castro.jpg`: “Palafitos de Castro en la costa de Chiloé”, Vanefernandez, Wikimedia Commons, CC BY-SA 4.0. La imagen se usa sin edición y se atribuye en el pie de página. Licencia: https://creativecommons.org/licenses/by-sa/4.0/

## Verificaciones

```powershell
python -m unittest discover -s tests -v
```
