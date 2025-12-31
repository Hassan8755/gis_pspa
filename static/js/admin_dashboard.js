// let currentStatus = null;
// let currentZone = "all";
// let map, markersLayer;

// document.addEventListener("DOMContentLoaded", function () {
//   map = L.map("map").setView([31.5497, 74.3436], 7);
//   L.tileLayer("https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png", {
//     maxZoom: 18,
//     attribution: "© OpenStreetMap",
//   }).addTo(map);

//   markersLayer = L.layerGroup().addTo(map);
// });

// function setStatus(status) {
//   currentStatus = status;
//   filterProjects();
// }

// function setZone(zone) {
//   currentZone = zone;
//   filterProjects();
// }

// // ✅ Combined filterProjects()
// function filterProjects() {
//   let projectRows = document.querySelectorAll("#projectsTable tbody tr");
//   let cancelledRows = document.querySelectorAll("#cancelledTable tbody tr");
//   let projectsTable = document.getElementById("projectsTable");
//   let cancelledTable = document.getElementById("cancelledTable");
//   let reactivateBtn = document.getElementById("reactivateBtn");

//   markersLayer.clearLayers();

//   if (!currentStatus) {
//     projectsTable.style.display = "none";
//     cancelledTable.style.display = "none";
//     if (reactivateBtn) reactivateBtn.style.display = "none";
//     return;
//   }

//   // ✅ Show Reactivate button only for Drop/On Hold
//   if (reactivateBtn) {
//     if (
//       currentStatus.toLowerCase().includes("drop") ||
//       currentStatus.toLowerCase().includes("hold")
//     ) {
//       reactivateBtn.style.display = "inline-block";
//     } else {
//       reactivateBtn.style.display = "none";
//     }
//   }

//   if (currentStatus === "Cancelled") {
//     projectsTable.style.display = "none";
//     cancelledTable.style.display = "block";

//     cancelledRows.forEach((row) => {
//       let zone = row.getAttribute("data-zone");
//       let zoneMatch =
//         currentZone === "all" ||
//         zone.toLowerCase() === currentZone.toLowerCase();
//       row.style.display = zoneMatch ? "" : "none";
//       if (zoneMatch) addMarker(row, "red");
//     });
//   } else {
//     projectsTable.style.display = "block";
//     cancelledTable.style.display = "none";

//     projectRows.forEach((row) => {
//       let status = row.getAttribute("data-status")?.toLowerCase().trim();
//       let zone = row.getAttribute("data-zone")?.toLowerCase().trim();
//       let statusMatch =
//         currentStatus.toLowerCase().trim() === "all"
//           ? status === "completed" || status === "in progress"
//           : status === currentStatus.toLowerCase().trim();
//       let zoneMatch =
//         currentZone === "all" || zone === currentZone.toLowerCase();

//       row.style.display = statusMatch && zoneMatch ? "" : "none";

//       if (statusMatch && zoneMatch) {
//         let color;
//         if (status === "completed") color = "green";
//         else if (status === "in progress") color = "orange";
//         else if (status === "drop site") color = "gray";
//         else if (status === "on hold site") color = "blue";
//         else color = "red";
//         addMarker(row, color);
//       }
//     });
//   }
// }

// function addMarker(row, color) {
//   let lat = parseFloat(row.getAttribute("data-lat"));
//   let lng = parseFloat(row.getAttribute("data-lng"));
//   let name =
//     row.getAttribute("data-name") ||
//     row.querySelector("td:nth-child(3)")?.innerText;
//   if (!lat || !lng) return;

//   let icon = L.circleMarker([lat, lng], {
//     color: color,
//     radius: 8,
//     fillOpacity: 0.8,
//   }).addTo(markersLayer);

//   icon.bindPopup(
//     `<b>${name}</b><br>Status: ${row.getAttribute(
//       "data-status"
//     )}<br>Zone: ${row.getAttribute("data-zone")}`
//   );
// }



// marker code start
/* ================= MAP SETUP ================= */
/* =========================================================
   GLOBAL STATE
=/* =========================================================
   GLOBAL STATE
========================================================= */
let map = null;
let markersLayer = null;
let activeStatus = "all";

/* =========================================================
   MAP INITIALIZATION
========================================================= */
function initMap() {
  if (map) return;

  map = L.map("map").setView([31.5204, 74.3587], 7);

  L.tileLayer("https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png", {
    attribution: "© OpenStreetMap"
  }).addTo(map);

  markersLayer = L.layerGroup().addTo(map);

  setTimeout(() => map.invalidateSize(), 300);
}

/* =========================================================
   MARKERS HANDLING
========================================================= */
function showMarkers(status = "all") {
  initMap();
  markersLayer.clearLayers();

  const filtered = projects.filter(p => {
    if (!p.latitude || !p.longitude) return false;
    if (status === "all") return true;
    return p.status && p.status.toLowerCase() === status.toLowerCase();
  });

  filtered.forEach(p => {
    let color = "blue";
    if (p.status === "Completed") color = "green";
    else if (p.status === "In Progress") color = "orange";
    else if (p.status === "On Hold") color = "red";
    else if (p.status === "Drop Site") color = "gray";

    const marker = L.circleMarker([p.latitude, p.longitude], {
      radius: 8,
      color,
      fillColor: color,
      fillOpacity: 0.85
    });

    marker.bindPopup(`
      <strong>${p.name}</strong><br>
      Status: ${p.status}<br>
      Zone: ${p.zone || "N/A"}<br>
      Contractor: ${p.contractor || "N/A"}
    `);

    markersLayer.addLayer(marker);
  });

  if (filtered.length > 0) {
    map.fitBounds(markersLayer.getBounds(), { padding: [40, 40] });
  }
}

/* =========================================================
   TABLE RENDERING
========================================================= */
function renderTable() {
  const zone = document.getElementById("zoneFilter")?.value.toLowerCase() || "all";
  const plant = document.getElementById("plantFilter")?.value.toLowerCase() || "all";
  const district = document.getElementById("districtFilter")?.value.toLowerCase() || "all";

  const tbody = document.getElementById("projectsTableBody");
  const table = document.getElementById("projectsTable");
  if (!tbody || !table) return;

  tbody.innerHTML = "";

  const filtered = projects.filter(p => {
    const status = p.status?.toLowerCase() || "";

    const matchStatus =
      activeStatus === "all" || status.includes(activeStatus.toLowerCase());

    const matchZone =
      zone === "all" || p.zone?.toLowerCase() === zone;

    const matchPlant =
      plant === "all" || p.plant_type?.toLowerCase() === plant;

    const matchDistrict =
      district === "all" || p.district?.toLowerCase() === district;

    return matchStatus && matchZone && matchPlant && matchDistrict;
  });

  filtered.forEach(p => {
    tbody.insertAdjacentHTML("beforeend", `
      <tr>
        <td>${p.id}</td>
        <td>${p.name}</td>
        <td>${p.zone || ""}</td>
        <td>${p.district || ""}</td>
        <td>${p.longitude || ""}</td>
        <td>${p.latitude || ""}</td>
        <td>${p.plant_type || ""}</td>
        <td>${p.status || ""}</td>
      </tr>
    `);
  });

  table.classList.remove("d-none");
}

/* =========================================================
   EXPORT / SELECT
========================================================= */
function toggleSelectAll(source) {
  document.querySelectorAll(".rowCheckbox").forEach(cb => {
    cb.checked = source.checked;
  });
}

function exportExcel() {
  let ids = [];
  document.querySelectorAll(".rowCheckbox:checked").forEach(cb => ids.push(cb.value));

  let url = `/export_excel_admin?status=${activeStatus}`;
  if (ids.length) url += `&ids=${ids.join(",")}`;
  window.location.href = url;
}

/* =========================================================
   REACTIVATE PROJECTS
========================================================= */
function reactivateSelected() {
  const selected = Array.from(document.querySelectorAll(".rowCheckbox:checked"))
    .map(cb => cb.value);

  if (!selected.length) {
    alert("Please select at least one project.");
    return;
  }

  let table;
  if (activeStatus.toLowerCase().includes("drop")) table = "drop_projects";
  else if (activeStatus.toLowerCase().includes("hold")) table = "onhold_projects";
  else {
    alert("Only Drop / On Hold projects can be reactivated.");
    return;
  }

  if (!confirm(`Reactivate ${selected.length} project(s)?`)) return;

  fetch("/bulk_reactivate", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ ids: selected, table })
  })
    .then(res => res.json())
    .then(data => {
      if (data.error) alert(data.error);
      else {
        alert(data.message);
        location.reload();
      }
    });
}

/* =========================================================
   DASHBOARD MODALS (ZONE / DISTRICT / PACKAGE / CONTRACTOR)
========================================================= */
function loadProgress(url, tableBodyId, modalId, key) {
  fetch(url)
    .then(res => res.json())
    .then(data => {
      const tbody = document.querySelector(`#${tableBodyId} tbody`);
      tbody.innerHTML = "";

      data[key].forEach(r => {
        tbody.insertAdjacentHTML("beforeend", `
          <tr>
            <td>${r[key.slice(0, -1)] || r.zone || r.district || r.package || r.contractor}</td>
            <td>${r.completed}</td>
            <td>${r.in_progress}</td>
            <td>${r.on_hold}</td>
            <td>${r.drop_site}</td>
          </tr>
        `);
      });

      new bootstrap.Modal(document.getElementById(modalId)).show();
    });
}

/* =========================================================
   OVERALL PROGRESS CHARTS
   <-- PLACE THIS OUTSIDE DOMContentLoaded
========================================================= */
function initOverallCharts() {
  // ===== Overall Progress =====
  const overallCanvas = document.getElementById("overallProgressChart");
  if (overallCanvas) {
    new Chart(overallCanvas, {
      type: "doughnut",
      data: {
        datasets: [{
          data: [
            overallProgressValue || 0,
            100 - (overallProgressValue || 0)
          ],
          backgroundColor: ["#4e54c8", "#e8e8e8"],
          borderWidth: 0
        }]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        cutout: "70%",
        plugins: { legend: { display: false } }
      }
    });
  }

  // ===== Beneficiaries Progress =====
  const benCanvas = document.getElementById("beneficiariesChart");
  if (benCanvas) {
    new Chart(benCanvas, {
      type: "doughnut",
      data: {
        datasets: [{
          data: [
            beneficiariesValue || 0,
            100 - (beneficiariesValue || 0)
          ],
          backgroundColor: ["#dc3545", "#f0f0f0"],
          borderWidth: 0
        }]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        cutout: "70%",
        plugins: { legend: { display: false } }
      }
    });
  }
}

/* =========================================================
   PAGE LOAD EVENTS
========================================================= */
document.addEventListener("DOMContentLoaded", () => {
  initMap();           // map only
  initOverallCharts(); // ✅ call charts on page load

  // Status cards
  document.querySelectorAll(".project-card").forEach(card => {
    card.addEventListener("click", () => {
      activeStatus = card.dataset.status;
      renderTable();
      showMarkers(activeStatus);
      document.getElementById("map")?.scrollIntoView({ behavior: "smooth" });
    });
  });

  // Filters
  ["zoneFilter", "plantFilter", "districtFilter"].forEach(id => {
    document.getElementById(id)?.addEventListener("change", renderTable);
  });

  // Progress cards
  document.getElementById("zoneProgressCard")
    ?.addEventListener("click", () =>
      loadProgress("/zone_progress_data", "zoneTable", "zoneModal", "zones")
    );

  document.getElementById("districtProgressCard")
    ?.addEventListener("click", () =>
      loadProgress("/district_progress_data", "districtTable", "districtModal", "districts")
    );

  document.getElementById("packageProgressCard")
    ?.addEventListener("click", () =>
      loadProgress("/package_progress_data", "packageTable", "packageModal", "packages")
    );

  document.getElementById("contractorProgressCard")
    ?.addEventListener("click", () =>
      loadProgress("/contractor_progress_data", "contractorTable", "contractorModal", "contractors")
    );
});
