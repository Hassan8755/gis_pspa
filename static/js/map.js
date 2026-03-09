console.log("✅ map.js loaded");

// ✅ 1) Check map container exists on this page
const mapEl = document.getElementById("map");
if (!mapEl) {
  console.warn("🟠 Map container not found (#map). Skipping map init on this page.");
} else if (window.mapInstance) {
  console.log("🟡 Map already initialized — skipping reinit");
} else {
  console.log("🗺️ Initializing map...");

  // ✅ 2) Init map safely
  window.mapInstance = L.map(mapEl).setView([31.5, 72.5], 7);

  // -----------------------------
  // Base Layers
  // -----------------------------
  const osm = L.tileLayer("https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png", {
    maxZoom: 18,
    attribution: "© OpenStreetMap contributors",
  }).addTo(window.mapInstance);

  const satellite = L.layerGroup([
    L.tileLayer(
      "https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}",
      { maxZoom: 18 }
    ),
    L.tileLayer(
      "https://services.arcgisonline.com/ArcGIS/rest/services/Reference/World_Boundaries_and_Places/MapServer/tile/{z}/{y}/{x}",
      { maxZoom: 18 }
    ),
  ]);

  // -----------------------------
  // Icon definitions
  // -----------------------------
  const icons = {
    Completed: L.icon({
      iconUrl: "https://maps.google.com/mapfiles/ms/icons/green-dot.png",
      iconSize: [32, 32],
      iconAnchor: [16, 32],
    }),
    "In Progress": L.icon({
      iconUrl: "https://maps.google.com/mapfiles/ms/icons/orange-dot.png",
      iconSize: [32, 32],
      iconAnchor: [16, 32],
    }),
    Cancelled: L.icon({
      iconUrl: "https://maps.google.com/mapfiles/ms/icons/red-dot.png",
      iconSize: [32, 32],
      iconAnchor: [16, 32],
    }),
  };

  // -----------------------------
  // Layers
  // -----------------------------
  const divisionHighlightLayer = L.layerGroup().addTo(window.mapInstance);
  const districtHighlightLayer = L.layerGroup().addTo(window.mapInstance);
  const tehsilHighlightLayer = L.layerGroup().addTo(window.mapInstance);

  const completedLayer = L.layerGroup().addTo(window.mapInstance);
  const inProgressLayer = L.layerGroup().addTo(window.mapInstance);
  const cancelledLayer = L.layerGroup().addTo(window.mapInstance);

  completedLayer.bringToFront && completedLayer.bringToFront();
  inProgressLayer.bringToFront && inProgressLayer.bringToFront();
  cancelledLayer.bringToFront && cancelledLayer.bringToFront();

  // -----------------------------
  // User location
  // -----------------------------
  let userMarker = null;
  if (navigator.geolocation) {
    navigator.geolocation.getCurrentPosition((pos) => {
      const lat = pos.coords.latitude;
      const lng = pos.coords.longitude;
      userMarker = L.circleMarker([lat, lng], {
        radius: 8,
        fillColor: "#007bff",
        color: "#fff",
        weight: 2,
        fillOpacity: 0.9,
      })
        .addTo(window.mapInstance)
        .bindPopup("📍 You are here")
        .openPopup();
    });
  }

  // -----------------------------
  // GeoJSON data (division/district/tehsil)
  // -----------------------------
  const GEO_DIVISION_PATH = "/static/geo/punjab_division_boundary.geojson";
  const GEO_DISTRICT_PATH = "/static/geo/punjab_district_boundary.geojson";
  const GEO_TEHSIL_PATH = "/static/geo/punjab_tehsil_boundary.geojson";

  let GEO_DIVISIONS_OBJ = null;
  let GEO_DISTRICTS_OBJ = null;
  let GEO_TEHSILS_OBJ = null;

  Promise.all([
    fetch(GEO_DIVISION_PATH).then(r => (r.ok ? r.json() : null)).catch(() => null),
    fetch(GEO_DISTRICT_PATH).then(r => (r.ok ? r.json() : null)).catch(() => null),
    fetch(GEO_TEHSIL_PATH).then(r => (r.ok ? r.json() : null)).catch(() => null)
  ])
    .then(([divs, dists, tehs]) => {
      GEO_DIVISIONS_OBJ = divs;
      GEO_DISTRICTS_OBJ = dists;
      GEO_TEHSILS_OBJ = tehs;
    })
    .catch(err => console.warn("Could not load boundary geojsons:", err));

  // -----------------------------
  // Helpers
  // -----------------------------
  function normalize(s) {
    if (s === null || s === undefined) return "";
    let str = String(s);
    try {
      str = str.normalize("NFKD").replace(/[\u0300-\u036f]/g, "");
    } catch (e) {}
    return str
      .toLowerCase()
      .replace(/\b(division|district|tehsil|city|saddar|sadar|cantt)\b/g, "")
      .replace(/[-_]/g, " ")
      .replace(/\s+/g, " ")
      .trim();
  }

  function findMatchingFeatures(geoObj, name) {
    if (!geoObj || !geoObj.features || !name) return [];
    const sel = normalize(name);
    if (!sel) return [];
    const altKeys = [
      "DIVISION","DIVISION_NAME","DIV",
      "DISTRICT","DISTRICT_NAME","DIST",
      "TEHSIL","TEHSIL_NAME",
      "NAME","name","NAME_1","NAME_2"
    ];
    return geoObj.features.filter(f => {
      if (!f || !f.properties) return false;
      for (const k of altKeys) {
        if (f.properties[k] && normalize(f.properties[k]) === sel) return true;
      }
      return Object.values(f.properties).some(v => normalize(v) === sel);
    });
  }

  function highlightByName(geoObj, name, layerGroup, style) {
    layerGroup.clearLayers();
    if (!geoObj || !name) return;
    const matches = findMatchingFeatures(geoObj, name);
    if (!matches || matches.length === 0) {
      console.debug(`No boundary match for "${name}"`);
      return;
    }
    L.geoJSON({ type: "FeatureCollection", features: matches }, {
      style: style || { color: "#ff7800", weight: 3, fillOpacity: 0.08 }
    }).addTo(layerGroup);
  }

  function clearAllHighlights() {
    divisionHighlightLayer.clearLayers();
    districtHighlightLayer.clearLayers();
    tehsilHighlightLayer.clearLayers();
  }

  function highlightProjectBoundaries(p) {
    if (!GEO_DIVISIONS_OBJ && !GEO_DISTRICTS_OBJ && !GEO_TEHSILS_OBJ) return;
    if (GEO_DIVISIONS_OBJ) {
      highlightByName(GEO_DIVISIONS_OBJ, p.division || p.Division || p.DIVISION, divisionHighlightLayer, {
        color: "#0057b8", weight: 2.5, fillOpacity: 0.04
      });
    }
    if (GEO_DISTRICTS_OBJ) {
      highlightByName(GEO_DISTRICTS_OBJ, p.district || p.District || p.DISTRICT, districtHighlightLayer, {
        color: "#00a95c", weight: 2.5, fillOpacity: 0.06
      });
    }
    if (GEO_TEHSILS_OBJ) {
      highlightByName(GEO_TEHSILS_OBJ, p.tehsil || p.Tehsil || p.TEHSIL, tehsilHighlightLayer, {
        color: "#ff7800", weight: 2.5, fillOpacity: 0.12
      });
    }
    completedLayer.bringToFront && completedLayer.bringToFront();
    inProgressLayer.bringToFront && inProgressLayer.bringToFront();
    cancelledLayer.bringToFront && cancelledLayer.bringToFront();
  }

  // -----------------------------
  // Distance Measuring Tool
  // -----------------------------
  let measureActive = false;
  let measurePoints = [];
  let measureLayer = null;
  let polyBtnDiv = null;

  function addDistancePoint(latlng) {
    if (!measureActive) return;
    measurePoints.push(latlng);
    L.circleMarker(latlng, {
      radius: 6,
      color: "red",
      fillColor: "red",
      fillOpacity: 1,
    }).addTo(window.mapInstance);

    if (measurePoints.length === 2) {
      if (measureLayer) window.mapInstance.removeLayer(measureLayer);
      measureLayer = L.polyline(measurePoints, { color: "red", weight: 4 }).addTo(window.mapInstance);
      const dist = measurePoints[0].distanceTo(measurePoints[1]) / 1000;
      L.popup()
        .setLatLng(measurePoints[1])
        .setContent(`<b>Distance:</b> ${dist.toFixed(2)} km`)
        .openOn(window.mapInstance);

      measurePoints = [];
      measureActive = false;
      window.mapInstance.getContainer().style.cursor = "";
      if (polyBtnDiv) {
        polyBtnDiv.style.background = "white";
        polyBtnDiv.style.color = "black";
      }
    }
  }

  // -----------------------------
  // Toast helper
  // -----------------------------
  function showToast(message, color = "#007bff") {
    const toast = document.createElement("div");
    toast.innerHTML = message;
    toast.style.position = "fixed";
    toast.style.top = "20px";
    toast.style.right = "20px";
    toast.style.background = color;
    toast.style.color = "white";
    toast.style.padding = "10px 20px";
    toast.style.borderRadius = "8px";
    toast.style.zIndex = 9999;
    toast.style.fontWeight = "500";
    toast.style.opacity = "0";
    toast.style.transition = "opacity 0.5s ease";
    document.body.appendChild(toast);

    setTimeout(() => { toast.style.opacity = "1"; }, 100);
    setTimeout(() => {
      toast.style.opacity = "0";
      setTimeout(() => toast.remove(), 500);
    }, 3000);
  }

  // -----------------------------
  // Load Projects from Flask API
  // -----------------------------
  function loadProjects() {
    fetch("/api/projects")
      .then((res) => res.json())
      .then((projects) => {
        console.log("✅ Projects fetched:", projects);
        completedLayer.clearLayers();
        inProgressLayer.clearLayers();
        cancelledLayer.clearLayers();

        projects.forEach((p) => {
          if (p.latitude && p.longitude) {
            const popupHTML = `
              <div style="max-width:250px;">
                <b>${p.name}</b><br>
                Status: ${p.status}<br>
                Division: ${p.division || "N/A"}<br>
                District: ${p.district || "N/A"}<br>
                Tehsil: ${p.tehsil || "N/A"}<br>
                Contractor: ${p.contractor || "N/A"}<br>
                ${
                  p.attachment_url
                    ? `<div style='margin-top:8px;'>
                         <a href="${p.attachment_url}" target="_blank" rel="noopener noreferrer">
                           <img src="${p.attachment_url}"
                                style="width:100%;border-radius:8px;border:1px solid #ccc;cursor:pointer;"
                                title="Click to view full image">
                         </a>
                       </div>`
                    : `<div style='margin-top:8px;color:#888;font-size:13px;'><i>No image available</i></div>`
                }
              </div>`;

            const marker = L.marker([p.latitude, p.longitude], {
              icon: icons[p.status] || icons["In Progress"],
            }).bindPopup(popupHTML);

            marker.on("click", () => {
              if (measureActive) addDistancePoint(marker.getLatLng());
              highlightProjectBoundaries(p);
            });
            marker.on("popupopen", () => highlightProjectBoundaries(p));
            marker.on("mouseover", () => highlightProjectBoundaries(p));
            marker.on("mouseout", () => clearAllHighlights());

            if (p.status === "Completed") completedLayer.addLayer(marker);
            else if (p.status === "In Progress") inProgressLayer.addLayer(marker);
            else if (p.status === "Cancelled") cancelledLayer.addLayer(marker);
          }
        });
      })
      .catch((err) => console.error("❌ Error loading projects:", err));
  }

  loadProjects();

  // -----------------------------
  // Map Click for Measure
  // -----------------------------
  window.mapInstance.on("click", function (e) {
    if (measureActive) addDistancePoint(e.latlng);
  });

  // -----------------------------
  // Measure Button
  // -----------------------------
  const polyBtn = L.control({ position: "topright" });
  polyBtn.onAdd = function () {
    const div = L.DomUtil.create("div", "leaflet-bar leaflet-control");
    div.innerHTML = '<a href="#" title="Measure distance">📏</a>';
    div.style.background = "white";
    div.style.padding = "5px";
    div.style.cursor = "pointer";
    L.DomEvent.disableClickPropagation(div);
    polyBtnDiv = div;

    div.onclick = function (e) {
      e.preventDefault();
      if (measureLayer) window.mapInstance.removeLayer(measureLayer);
      measurePoints = [];
      measureActive = !measureActive;

      if (measureActive) {
        window.mapInstance.getContainer().style.cursor = "crosshair";
        div.style.background = "#007bff";
        div.style.color = "white";
        showToast("📏 Measuring ON — Click two points");
      } else {
        window.mapInstance.getContainer().style.cursor = "";
        div.style.background = "white";
        div.style.color = "black";
        showToast("❌ Measuring OFF", "#dc3545");
      }
    };
    return div;
  };
  polyBtn.addTo(window.mapInstance);

  // -----------------------------
  // Layers + Legend
  // -----------------------------
  L.control
    .layers(
      { "🗺️ OSM": osm, "🛰️ Satellite": satellite },
      {
        "✅ Completed": completedLayer,
        "🟠 In Progress": inProgressLayer,
        "🔴 Cancelled": cancelledLayer,
      },
      { collapsed: false }
    )
    .addTo(window.mapInstance);

  const legend = L.control({ position: "bottomright" });
  legend.onAdd = function () {
    const div = L.DomUtil.create("div", "info legend");
    div.style.background = "white";
    div.style.padding = "10px 15px";
    div.style.borderRadius = "8px";
    div.style.boxShadow = "0px 2px 6px rgba(0,0,0,0.3)";
    div.innerHTML = `
      <b>Legend</b><br>
      <img src="https://maps.google.com/mapfiles/ms/icons/green-dot.png" style="width:20px;"> Completed<br>
      <img src="https://maps.google.com/mapfiles/ms/icons/orange-dot.png" style="width:20px;"> In Progress<br>
      <img src="https://maps.google.com/mapfiles/ms/icons/red-dot.png" style="width:20px;"> Cancelled<br>
      <span style="color:#007bff;">●</span> You are here
    `;
    return div;
  };
  legend.addTo(window.mapInstance);
}
