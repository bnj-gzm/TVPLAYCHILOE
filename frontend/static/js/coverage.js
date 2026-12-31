(() => {
  const root = document.querySelector("[data-map-localities]");
  if (!root) return;

  const localities = JSON.parse(root.dataset.mapLocalities);
  const offices = JSON.parse(root.dataset.mapOffices);
  const localityByKey = new Map(localities.map((locality) => [locality.key, locality]));
  const officeByKey = new Map(offices.map((office) => [office.key, office]));
  const nameNode = document.querySelector("#selected-locality-name");
  const noteNode = document.querySelector("#selected-locality-note");
  const planNode = document.querySelector("#selected-plan-summary");
  const plansLink = document.querySelector("#selected-plans-link");
  const officeNode = document.querySelector("#selected-office-details");
  const mapNode = document.querySelector("#coverage-map");
  let statusNode = root.querySelector("#map-config-status");
  let selectedKey = localities[0]?.key;
  let map;
  const markers = new Map();
  const positions = new Map();

  const setText = (parent, tag, className, text) => {
    const node = document.createElement(tag);
    if (className) node.className = className;
    node.textContent = text;
    parent.append(node);
    return node;
  };

  const makeWhatsAppUrl = (message) =>
    `https://wa.me/${root.dataset.whatsappNumber}?text=${encodeURIComponent(message)}`;

  const renderOffice = (locality) => {
    officeNode.replaceChildren();
    const office = officeByKey.get(locality.key);
    if (!office) {
      setText(officeNode, "p", "office-unlisted", "Localidad de servicio. No hay una dirección de oficina publicada en Castro.");
      const serviceLink = setText(officeNode, "a", "office-action-link", "Ver planes de Castro ↗");
      serviceLink.href = `/planes?localidad=${encodeURIComponent(locality.key)}`;
      return;
    }

    setText(officeNode, "p", "office-locality-label", `Oficina TV Play · ${office.locality}`);
    setText(officeNode, "p", "office-address", office.address);
    const actions = document.createElement("div");
    actions.className = "office-detail-actions";
    const mapsLink = setText(actions, "a", "office-action-link", "Cómo llegar ↗");
    mapsLink.href = office.maps_url;
    mapsLink.target = "_blank";
    mapsLink.rel = "noopener noreferrer";
    const message = `Hola, quisiera consultar por la oficina TV Play de ${office.locality}, en ${office.full_address}.`;
    const whatsappLink = setText(actions, "a", "office-action-link", "Consultar por WhatsApp ↗");
    whatsappLink.href = makeWhatsAppUrl(message);
    whatsappLink.target = "_blank";
    whatsappLink.rel = "noopener noreferrer";
    officeNode.append(actions);
  };

  const renderPlans = (locality) => {
    planNode.replaceChildren();
    const internet = document.createElement("p");
    internet.className = "map-plan-line";
    internet.append(document.createTextNode("Internet · "));
    setText(internet, "strong", "", locality.internet.map((plan) => `${plan.speed} · ${plan.price_label}`).join("  /  "));
    planNode.append(internet);
    const duo = document.createElement("p");
    duo.className = "map-plan-line";
    duo.append(document.createTextNode("Dúo TV + Internet · "));
    setText(duo, "strong", "", locality.duo.map((plan) => `${plan.speed} · ${plan.price_label}`).join("  /  "));
    planNode.append(duo);
    plansLink.href = `/planes?localidad=${encodeURIComponent(locality.key)}`;
    plansLink.textContent = `Ver planes de ${locality.name} ↗`;
  };

  const selectLocality = (key, moveMap = true) => {
    const locality = localityByKey.get(key);
    if (!locality) return;
    selectedKey = key;
    nameNode.textContent = locality.name;
    noteNode.textContent = "Localidad de referencia; la disponibilidad se confirma por dirección y factibilidad técnica.";
    renderPlans(locality);
    renderOffice(locality);
    document.querySelectorAll("[data-map-locality]").forEach((button) => {
      const active = button.dataset.mapLocality === key;
      button.classList.toggle("is-active", active);
      button.setAttribute("aria-pressed", String(active));
    });
    document.querySelectorAll("[data-office-locality]").forEach((button) => {
      button.classList.toggle("is-active", button.dataset.officeLocality === key);
    });
    markers.forEach((marker, markerKey) => {
      marker.getElement()?.classList.toggle("is-selected", markerKey === key);
    });
    if (map && moveMap) {
      const position = positions.get(key) || [locality.map_lat, locality.map_lon];
      map.flyTo(position, Math.max(map.getZoom(), key === "castro" ? 10 : 11), { duration: 0.7 });
    }
  };

  const openOfficeInfo = (office, marker) => {
    if (!office || !marker) return;
    const content = document.createElement("div");
    content.className = "leaflet-info-card";
    setText(content, "p", "leaflet-info-kicker", "OFICINA TV PLAY CHILOÉ");
    setText(content, "h3", "", office.locality);
    setText(content, "p", "leaflet-info-address", office.full_address);
    if (office.map_precision === "street") {
      setText(content, "p", "leaflet-info-note", "Marcador de referencia en la calle; confirma la ubicación con las indicaciones.");
    }
    const actions = document.createElement("div");
    actions.className = "leaflet-info-actions";
    const directions = setText(actions, "a", "leaflet-info-button", "Cómo llegar ↗");
    directions.href = office.maps_url;
    directions.target = "_blank";
    directions.rel = "noopener noreferrer";
    const whatsapp = setText(actions, "a", "leaflet-info-button leaflet-info-whatsapp", "Consultar por WhatsApp ↗");
    whatsapp.href = makeWhatsAppUrl(`Hola, quisiera consultar por la oficina TV Play de ${office.locality}, en ${office.full_address}.`);
    whatsapp.target = "_blank";
    whatsapp.rel = "noopener noreferrer";
    content.append(actions);
    marker.bindPopup(content, { maxWidth: 340, closeButton: true, className: "leaflet-violet-popup" }).openPopup();
  };

  const openLocalityInfo = (locality, marker) => {
    const content = document.createElement("div");
    content.className = "leaflet-info-card";
    setText(content, "p", "leaflet-info-kicker", "LOCALIDAD DE SERVICIO");
    setText(content, "h3", "", locality.name);
    setText(content, "p", "leaflet-info-address", "Localidad de referencia. Factibilidad sujeta a revisión técnica por dirección.");
    const link = setText(content, "a", "leaflet-info-button", "Consultar planes ↗");
    link.href = `/planes?localidad=${encodeURIComponent(locality.key)}`;
    marker.bindPopup(content, { maxWidth: 340, closeButton: true, className: "leaflet-violet-popup" }).openPopup();
  };

  const ensureStatusNode = () => {
    if (statusNode?.isConnected) return statusNode;
    const mapStage = root.querySelector(".map-stage");
    if (!mapStage) return null;
    statusNode = document.createElement("div");
    statusNode.id = "map-config-status";
    statusNode.className = "map-config-status";
    statusNode.setAttribute("role", "status");
    mapStage.append(statusNode);
    return statusNode;
  };

  const showMapError = (message) => {
    const status = ensureStatusNode();
    if (!status) {
      console.error("TV Play cobertura: falta .map-stage para mostrar el estado del mapa.");
      return;
    }
    status.hidden = false;
    status.textContent = message;
    mapNode?.classList.add("map-not-configured");
  };

  const hideMapStatus = () => {
    const status = ensureStatusNode();
    if (status) status.hidden = true;
    mapNode?.classList.remove("map-not-configured");
  };

  const makeMarkerIcon = (kind) => window.L.divIcon({
    className: "leaflet-marker-shell",
    html: `<span class="leaflet-violet-marker is-${kind}" aria-hidden="true"><i></i></span>`,
    iconSize: [30, 38],
    iconAnchor: [15, 34],
    popupAnchor: [0, -30],
  });

  const createMarker = (key, position, title, office = null) => {
    const marker = window.L.marker(position, {
      icon: makeMarkerIcon(office ? "office" : "service"),
      title,
      alt: title,
      keyboard: true,
      riseOnHover: true,
    }).addTo(map);
    marker.on("click", () => {
      selectLocality(key, false);
      if (office) openOfficeInfo(office, marker);
      else openLocalityInfo(localityByKey.get(key), marker);
    });
    markers.set(key, marker);
    positions.set(key, position);
    return marker;
  };

  const initMap = () => {
    if (!mapNode) return;
    if (!window.L) {
      showMapError("No se pudo cargar Leaflet. Recarga la página o revisa los recursos locales del mapa.");
      return;
    }
    try {
      const center = JSON.parse(root.dataset.mapCenter);
      const tileUrl = root.dataset.mapTileUrl;
      const attribution = root.dataset.mapTileAttribution;
      if (!tileUrl || !attribution) throw new Error("Falta la configuración del proveedor de teselas.");

      map = window.L.map(mapNode, {
        center: [center.lat, center.lon],
        zoom: 8,
        zoomControl: true,
        scrollWheelZoom: true,
        attributionControl: true,
        preferCanvas: true,
      });
      const tileLayer = window.L.tileLayer(tileUrl, {
        minZoom: 3,
        maxZoom: 19,
        attribution,
        subdomains: "abcd",
        updateWhenIdle: true,
        keepBuffer: 2,
      }).addTo(map);
      let firstTileLoaded = false;
      tileLayer.once("tileload", () => {
        firstTileLoaded = true;
        hideMapStatus();
      });
      tileLayer.on("tileerror", () => {
        if (!firstTileLoaded) showMapError("El mapa se inicializó, pero no se pudieron cargar las teselas. Revisa la conexión o la configuración del proveedor.");
      });

      const bounds = [];
      const castro = localityByKey.get("castro");
      if (castro) {
        const position = [castro.map_lat, castro.map_lon];
        createMarker("castro", position, "Castro · localidad de servicio");
        bounds.push(position);
      }
      offices.forEach((office) => {
        const position = [office.map_lat, office.map_lon];
        if (position.some((value) => !Number.isFinite(value))) return;
        createMarker(office.key, position, `Oficina TV Play ${office.locality}`, office);
        bounds.push(position);
      });
      if (bounds.length) map.fitBounds(window.L.latLngBounds(bounds), { padding: [48, 48], maxZoom: 10 });
      map.whenReady(() => {
        window.setTimeout(() => map.invalidateSize({ pan: false }), 120);
      });
      selectLocality(selectedKey, false);
      if (tileLayer.isLoading()) showMapError("Preparando las teselas del mapa…");
    } catch (error) {
      console.error("TV Play cobertura: falló la inicialización de Leaflet.", error);
      showMapError("No se pudo inicializar el mapa interactivo. Revisa la configuración de Leaflet y del proveedor de teselas.");
    }
  };

  document.querySelectorAll("[data-map-locality]").forEach((button) => {
    button.addEventListener("click", () => selectLocality(button.dataset.mapLocality));
  });
  document.querySelectorAll("[data-office-locality]").forEach((button) => {
    button.addEventListener("click", () => {
      const key = button.dataset.officeLocality;
      selectLocality(key);
      const marker = markers.get(key);
      if (map && marker) {
        map.flyTo(positions.get(key), 15, { duration: 0.7 });
        openOfficeInfo(officeByKey.get(key), marker);
      }
    });
  });

  selectLocality(selectedKey, false);
  initMap();

  const inquiry = document.querySelector("[data-coverage-inquiry]");
  inquiry?.addEventListener("submit", (event) => {
    event.preventDefault();
    const form = new FormData(inquiry);
    const locality = String(form.get("localidad") || "").trim();
    const address = String(form.get("direccion") || "").trim();
    const phone = String(form.get("contacto") || "").trim();
    if (!locality || !address) return;
    const message = [
      "Hola, quisiera consultar factibilidad de cobertura con TV Play Chiloé.",
      `Localidad: ${locality}.`,
      `Dirección o sector: ${address}.`,
      phone ? `Número de contacto: ${phone}.` : "Número de contacto: no indicado.",
      "Entiendo que la cobertura está sujeta a verificación técnica.",
    ].join(" ");
    window.open(makeWhatsAppUrl(message), "_blank", "noopener,noreferrer");
  });
})();
