// /* =========================================================
//    GLOBAL STATE
// ========================================================= */
// let map = null;
// let markersLayer = null;
// let activeStatus = "all";

// /* =========================================================
//    MAP INITIALIZATION
// ========================================================= */
// function initMap() {
//   if (map) return;

//   map = L.map("map").setView([31.5204, 74.3587], 7);

//   L.tileLayer("https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png", {
//     attribution: "© OpenStreetMap"
//   }).addTo(map);

//   markersLayer = L.layerGroup().addTo(map);

//   setTimeout(() => map.invalidateSize(), 300);
// }

// /* =========================================================
//    MARKERS HANDLING
// ========================================================= */
// function showMarkers(status = "all") {
//   initMap();
//   markersLayer.clearLayers();

//   const filtered = projects.filter(p => {
//     if (!p.latitude || !p.longitude) return false;
//     if (status === "all") return true;
//     return p.status && p.status.toLowerCase() === status.toLowerCase();
//   });

//   filtered.forEach(p => {
//     let color = "blue";
//     if (p.status === "Completed") color = "green";
//     else if (p.status === "In Progress") color = "orange";
//     else if (p.status === "On Hold") color = "red";
//     else if (p.status === "Drop Site") color = "gray";

//     const marker = L.circleMarker([p.latitude, p.longitude], {
//       radius: 8,
//       color,
//       fillColor: color,
//       fillOpacity: 0.85
//     });

//     marker.bindPopup(`
//       <strong>${p.name}</strong><br>
//       Status: ${p.status}<br>
//       Zone: ${p.zone || "N/A"}<br>
//       Contractor: ${p.contractor || "N/A"}
//     `);

//     markersLayer.addLayer(marker);
//   });

//   if (filtered.length > 0) {
//     map.fitBounds(markersLayer.getBounds(), { padding: [40, 40] });
//   }
// }

// /* =========================================================
//    TABLE RENDERING
// ========================================================= */
// function renderTable() {
//   const zone = document.getElementById("zoneFilter")?.value.toLowerCase() || "all";
//   const plant = document.getElementById("plantFilter")?.value.toLowerCase() || "all";
//   const district = document.getElementById("districtFilter")?.value.toLowerCase() || "all";

//   const tbody = document.getElementById("projectsTableBody");
//   const table = document.getElementById("projectsTable");
//   if (!tbody || !table) return;

//   tbody.innerHTML = "";

//   const filtered = projects.filter(p => {
//     const status = p.status?.toLowerCase() || "";

//     const matchStatus =
//       activeStatus === "all" || status.includes(activeStatus.toLowerCase());

//     const matchZone =
//       zone === "all" || p.zone?.toLowerCase() === zone;

//     const matchPlant =
//       plant === "all" || p.plant_type?.toLowerCase() === plant;

//     const matchDistrict =
//       district === "all" || p.district?.toLowerCase() === district;

//     return matchStatus && matchZone && matchPlant && matchDistrict;
//   });

//   filtered.forEach(p => {
//     tbody.insertAdjacentHTML("beforeend", `
//       <tr>
//         <td>${p.id}</td>
//         <td>${p.name}</td>
//         <td>${p.zone || ""}</td>
//         <td>${p.district || ""}</td>
//         <td>${p.longitude || ""}</td>
//         <td>${p.latitude || ""}</td>
//         <td>${p.plant_type || ""}</td>
//         <td>${p.status || ""}</td>
//       </tr>
//     `);
//   });

//   table.classList.remove("d-none");
// }

// /* =========================================================
//    EXPORT / SELECT
// ========================================================= */
// function toggleSelectAll(source) {
//   document.querySelectorAll(".rowCheckbox").forEach(cb => {
//     cb.checked = source.checked;
//   });
// }

// function exportExcel() {
//   let ids = [];
//   document.querySelectorAll(".rowCheckbox:checked").forEach(cb => ids.push(cb.value));

//   let url = `/export_excel_admin?status=${activeStatus}`;
//   if (ids.length) url += `&ids=${ids.join(",")}`;
//   window.location.href = url;
// }

// /* =========================================================
//    REACTIVATE PROJECTS
// ========================================================= */
// function reactivateSelected() {
//   const selected = Array.from(document.querySelectorAll(".rowCheckbox:checked"))
//     .map(cb => cb.value);

//   if (!selected.length) {
//     alert("Please select at least one project.");
//     return;
//   }

//   let table;
//   if (activeStatus.toLowerCase().includes("drop")) table = "drop_projects";
//   else if (activeStatus.toLowerCase().includes("hold")) table = "onhold_projects";
//   else {
//     alert("Only Drop / On Hold projects can be reactivated.");
//     return;
//   }

//   if (!confirm(`Reactivate ${selected.length} project(s)?`)) return;

//   fetch("/bulk_reactivate", {
//     method: "POST",
//     headers: { "Content-Type": "application/json" },
//     body: JSON.stringify({ ids: selected, table })
//   })
//     .then(res => res.json())
//     .then(data => {
//       if (data.error) alert(data.error);
//       else {
//         alert(data.message);
//         location.reload();
//       }
//     });
// }

// /* =========================================================
//    DASHBOARD MODALS (ZONE / DISTRICT / PACKAGE / CONTRACTOR)
// ========================================================= */
// function loadProgress(url, tableBodyId, modalId, key) {
//   fetch(url)
//     .then(res => res.json())
//     .then(data => {
//       const tbody = document.querySelector(`#${tableBodyId} tbody`);
//       tbody.innerHTML = "";

//       data[key].forEach(r => {
//         tbody.insertAdjacentHTML("beforeend", `
//           <tr>
//             <td>${r[key.slice(0, -1)] || r.zone || r.district || r.package || r.contractor}</td>
//             <td>${r.completed}</td>
//             <td>${r.in_progress}</td>
//             <td>${r.on_hold}</td>
//             <td>${r.drop_site}</td>
//           </tr>
//         `);
//       });

//       new bootstrap.Modal(document.getElementById(modalId)).show();
//     });
// }

// /* =========================================================
//    OVERALL PROGRESS CHARTS
//    <-- PLACE THIS OUTSIDE DOMContentLoaded
// ========================================================= */
// function initOverallCharts() {
//   // ===== Overall Progress =====
//   const overallCanvas = document.getElementById("overallProgressChart");
//   if (overallCanvas) {
//     new Chart(overallCanvas, {
//       type: "doughnut",
//       data: {
//         datasets: [{
//           data: [
//             overallProgressValue || 0,
//             100 - (overallProgressValue || 0)
//           ],
//           backgroundColor: ["#4e54c8", "#e8e8e8"],
//           borderWidth: 0
//         }]
//       },
//       options: {
//         responsive: true,
//         maintainAspectRatio: false,
//         cutout: "70%",
//         plugins: { legend: { display: false } }
//       }
//     });
//   }

//   // ===== Beneficiaries Progress =====
//   const benCanvas = document.getElementById("beneficiariesChart");
//   if (benCanvas) {
//     new Chart(benCanvas, {
//       type: "doughnut",
//       data: {
//         datasets: [{
//           data: [
//             beneficiariesValue || 0,
//             100 - (beneficiariesValue || 0)
//           ],
//           backgroundColor: ["#dc3545", "#f0f0f0"],
//           borderWidth: 0
//         }]
//       },
//       options: {
//         responsive: true,
//         maintainAspectRatio: false,
//         cutout: "70%",
//         plugins: { legend: { display: false } }
//       }
//     });
//   }
// }

// /* =========================================================
//    PAGE LOAD EVENTS
// ========================================================= */
// document.addEventListener("DOMContentLoaded", () => {
//   initMap();           // map only
//   initOverallCharts(); // ✅ call charts on page load

//   // Status cards
//   document.querySelectorAll(".project-card").forEach(card => {
//     card.addEventListener("click", () => {
//       activeStatus = card.dataset.status;
//       renderTable();
//       showMarkers(activeStatus);
//       document.getElementById("map")?.scrollIntoView({ behavior: "smooth" });
//     });
//   });

//   // Filters
//   ["zoneFilter", "plantFilter", "districtFilter"].forEach(id => {
//     document.getElementById(id)?.addEventListener("change", renderTable);
//   });

//   // Progress cards
//   document.getElementById("zoneProgressCard")
//     ?.addEventListener("click", () =>
//       loadProgress("/zone_progress_data", "zoneTable", "zoneModal", "zones")
//     );

//   document.getElementById("districtProgressCard")
//     ?.addEventListener("click", () =>
//       loadProgress("/district_progress_data", "districtTable", "districtModal", "districts")
//     );

//   document.getElementById("packageProgressCard")
//     ?.addEventListener("click", () =>
//       loadProgress("/package_progress_data", "packageTable", "packageModal", "packages")
//     );

//   document.getElementById("contractorProgressCard")
//     ?.addEventListener("click", () =>
//       loadProgress("/contractor_progress_data", "contractorTable", "contractorModal", "contractors")
//     );
// });
// // JavaScript Pagination 

// let currentPage = 1;
// const recordsPerPage = 20;
// let filteredProjects = [];
// let currentStatus = "all";

// function showProjects(status) {
//   currentStatus = status;
//   currentPage = 1;

//   // Filter by status
//   filteredProjects = (status === "all")
//     ? projects
//     : projects.filter(p => p.status === status);

//   document.getElementById("projectsTable").classList.remove("d-none");
//   document.getElementById("paginationControls").classList.remove("d-none");

//   renderTable();
// }

// function renderTable() {
//   const tbody = document.getElementById("projectsTableBody");
//   tbody.innerHTML = "";

//   const start = (currentPage - 1) * recordsPerPage;
//   const end = start + recordsPerPage;
//   const pageData = filteredProjects.slice(start, end);

//   pageData.forEach(p => {
//     tbody.innerHTML += `
//       <tr>
//         <td>${p.id}</td>
//         <td>${p.name}</td>
//         <td>${p.zone}</td>
//         <td>${p.district}</td>
//         <td>${p.longitude}</td>
//         <td>${p.latitude}</td>
//         <td>${p.plant_type}</td>
//         <td>${p.status}</td>
//       </tr>
//     `;
//   });

//   const totalPages = Math.ceil(filteredProjects.length / recordsPerPage);
//   document.getElementById("pageInfo").innerText = `Page ${currentPage} of ${totalPages}`;

//   document.getElementById("prevPage").disabled = currentPage === 1;
//   document.getElementById("nextPage").disabled = currentPage === totalPages;
// }

// // Pagination buttons
// document.getElementById("prevPage").addEventListener("click", () => {
//   if (currentPage > 1) {
//     currentPage--;
//     renderTable();
//   }
// });

// document.getElementById("nextPage").addEventListener("click", () => {
//   const totalPages = Math.ceil(filteredProjects.length / recordsPerPage);
//   if (currentPage < totalPages) {
//     currentPage++;
//     renderTable();
//   }
// });

// // Card click events
// document.querySelectorAll(".project-card").forEach(card => {
//   card.addEventListener("click", function () {
//     const status = this.getAttribute("data-status");
//     showProjects(status);
//   });
// });

/* =========================================================
   GLOBAL STATE
========================================================= */
let map = null;
let markersLayer = null;
let activeStatus = "all";

let currentPage = 1;
const recordsPerPage = 20;
let filteredProjects = [];
let currentStatus = "all";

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
function showMarkers(projectsToShow = projects) {
  initMap();
  markersLayer.clearLayers();

  const filtered = projectsToShow.filter(p => p.latitude && p.longitude);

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
  const tbody = document.getElementById("projectsTableBody");
  tbody.innerHTML = "";

  const start = (currentPage - 1) * recordsPerPage;
  const end = start + recordsPerPage;
  const pageData = filteredProjects.slice(start, end);

  pageData.forEach(p => {
    tbody.innerHTML += `
  <tr data-status="${p.status}">
    <td>${p.id}</td>
    <td>
      <a href="/project/${p.id}" class="fw-semibold text-primary text-decoration-none">
        ${p.name}
      </a>
    </td>
    <td>${p.zone || ""}</td>
    <td>${p.district || ""}</td>
    <td>${p.longitude || ""}</td>
    <td>${p.latitude || ""}</td>
    <td>${p.plant_type || ""}</td>
    <td>${p.status || ""}</td>
    <td>${p.progress_percent || 0}%</td>

  </tr>
`;


  });

  const totalPages = Math.ceil(filteredProjects.length / recordsPerPage);
  document.getElementById("pageInfo").innerText = `Page ${currentPage} of ${totalPages}`;

  document.getElementById("prevPage").disabled = currentPage === 1;
  document.getElementById("nextPage").disabled = currentPage === totalPages;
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
   DASHBOARD MODALS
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
            <td>
              ${key === "districts"
                ? `<a href="#" class="district-link" data-district="${r.district}">
                     ${r.district}
                   </a>`
                : (r.zone || r.package || r.contractor)
              }
            </td>
              <!-- 🔥 NEW COLUMN -->
            <td class="fw-bold ">${r.total_sites}</td>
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
========================================================= */
function initOverallCharts() {
  const overallCanvas = document.getElementById("overallProgressChart");
  if (overallCanvas) {
    new Chart(overallCanvas, {
      type: "doughnut",
      data: {
        datasets: [{
          data: [overallProgressValue || 0, 100 - (overallProgressValue || 0)],
          backgroundColor: ["#4e54c8", "#e8e8e8"],
          borderWidth: 0
        }]
      },
      options: { responsive: true, maintainAspectRatio: false, cutout: "70%", plugins: { legend: { display: false } } }
    });
  }

  const benCanvas = document.getElementById("beneficiariesChart");
  if (benCanvas) {
    new Chart(benCanvas, {
      type: "doughnut",
      data: {
        datasets: [{
          data: [beneficiariesValue || 0, 100 - (beneficiariesValue || 0)],
          backgroundColor: ["#dc3545", "#f0f0f0"],
          borderWidth: 0
        }]
      },
      options: { responsive: true, maintainAspectRatio: false, cutout: "70%", plugins: { legend: { display: false } } }
    });
  }
}

/* =========================================================
   PAGE LOAD EVENTS
========================================================= */
document.addEventListener("DOMContentLoaded", () => {
  initMap();
  initOverallCharts();

  // Status cards click: show table + pagination + map markers
  document.querySelectorAll(".project-card").forEach(card => {
    card.addEventListener("click", function () {
      const status = this.dataset.status;
      currentStatus = status;
      currentPage = 1;

      // Filter projects based on status
      filteredProjects = (status === "all")
  ? projects
  : projects.filter(p => p.status === status);

      // Show table & pagination only on click
      document.getElementById("projectsTable").classList.remove("d-none");
      document.getElementById("paginationControls").classList.remove("d-none");

      renderTable();
      showMarkers(filteredProjects); // <- pass filteredProjects
      document.getElementById("map")?.scrollIntoView({ behavior: "smooth" });
    });
  });

  // 🔹 Add this block HERE
  function populateFilters() {
    const zoneSelect = document.getElementById("zoneFilter");
    const districtSelect = document.getElementById("districtFilter");
    const plantSelect = document.getElementById("plantFilter");

    const zones = [...new Set(projects.map(p => p.zone).filter(z => z))];
    const districts = [...new Set(projects.map(p => p.district).filter(d => d))];
    const plants = [...new Set(projects.map(p => p.plant_type).filter(pt => pt))];

    function fillSelect(select, values) {
      select.innerHTML = '<option value="all">All</option>';
      values.forEach(v => {
        const option = document.createElement("option");
        option.value = v.toLowerCase();
        option.textContent = v;
        select.appendChild(option);
      });
    }

    fillSelect(zoneSelect, zones);
    fillSelect(districtSelect, districts);
    fillSelect(plantSelect, plants);
  }

  populateFilters(); // ✅ This must be called before attaching change listeners


  // Filters
 // Filters
// Filters
["zoneFilter", "plantFilter", "districtFilter"].forEach(id => {
  document.getElementById(id)?.addEventListener("change", () => {
    const zone = document.getElementById("zoneFilter").value.toLowerCase() || "all";
    const plant = document.getElementById("plantFilter").value.toLowerCase() || "all";
    const district = document.getElementById("districtFilter").value.toLowerCase() || "all";

    filteredProjects = projects.filter(p => {
      // match currentStatus first
      const matchStatus = currentStatus === "all" || (p.status || "").toLowerCase() === currentStatus.toLowerCase();
      const matchZone = zone === "all" || (p.zone || "").toLowerCase() === zone;
      const matchPlant = plant === "all" || (p.plant_type || "").toLowerCase() === plant;
      const matchDistrict = district === "all" || (p.district || "").toLowerCase() === district;

      return matchStatus && matchZone && matchPlant && matchDistrict;
    });

    currentPage = 1;
    renderTable();
    showMarkers(filteredProjects);
  });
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

// Pagination buttons
document.getElementById("prevPage").addEventListener("click", () => {
  if (currentPage > 1) {
    currentPage--;
    renderTable();
  }
});

document.getElementById("nextPage").addEventListener("click", () => {
  const totalPages = Math.ceil(filteredProjects.length / recordsPerPage);
  if (currentPage < totalPages) {
    currentPage++;
    renderTable();
  }
});


// Card click events district code start
document.addEventListener("click", function (e) {
  if (e.target.classList.contains("district-link")) {
    e.preventDefault();
    const district = e.target.dataset.district;
    loadDistrictSites(district);
  }
});

function loadDistrictSites(district) {
  fetch(`/district_sites/${district}`)
    .then(res => res.json())
    .then(data => {
      const tbody = document.querySelector("#siteTable tbody");
      tbody.innerHTML = "";

      data.forEach((site, index) => {   // <-- index added here
        tbody.innerHTML += `
          <tr>
            <td>${index + 1}</td>      <!-- Serial Number -->
            <td>${site.name}</td>
            <td>${site.category}</td>
            <td>${site.progress}%</td>
            <td>
             <button class="btn btn-sm btn-primary"
                      onclick="window.location.href='/project/${site.id}'">
                View
              </button>

            </td>
          </tr>
        `;
      });

      new bootstrap.Modal(document.getElementById("siteModal")).show();
    });
}

function showProgress(progressData) {
  let html = "";
  progressData.forEach(p => {
    html += `<li>${p.label} : ${p.percent}%</li>`;
  });

  Swal.fire({
    title: "Site Progress Detail",
    html: `<ul class="text-start">${html}</ul>`
  });
}
// Card click events district code end