
// asal code 
console.log("✅ script.js loaded successfully");

// START: View & Update buttons delegation
document.body.addEventListener('click', function(e) {
  const viewBtn = e.target.closest('.view-btn');
  const updateBtn = e.target.closest('.update-btn');

  if (viewBtn) {
    e.preventDefault();
    const id = viewBtn.dataset.id;
    viewProject(id);
  }

  if (updateBtn) {
    e.preventDefault();
    const id = updateBtn.dataset.id;
    openUpdateModal(id);
  }
});
// END: View & Update buttons delegation

// START: View project details
function viewProject(id) {
  fetch(`/get_project/${id}`)
    .then(r => r.json())
    .then(data => {
      let html = '<dl class="row">';
      for (let k in data) {
        html += `<dt class="col-sm-4">${k}</dt><dd class="col-sm-8">${data[k] || ''}</dd>`;
      }
      html += '</dl>';
      document.getElementById('viewContent').innerHTML = html;
      new bootstrap.Modal(document.getElementById('viewModal')).show();
    });
}
// END: View project details

// START: Open update modal with form
function openUpdateModal(id) {
  fetch(`/get_project/${id}`)
    .then(r => r.json())
    .then(data => {
      const form = document.createElement('form');
      form.method = 'POST';
      form.action = `/update_project/${id}`;
      form.enctype = 'multipart/form-data';

      const fields = [
        {label:'Name', name:'name', type:'text'},
        {label:'District', name:'district_selector', type:'text'},
        {label:'Division', name:'division_projects', type:'text'},
        {label:'Longitude', name:'longitude', type:'text'},
        {label:'Latitude', name:'latitude', type:'text'},
        {label:'Code', name:'code', type:'text'},
        {label:'Zone', name:'zone_selector', type:'text'},
        {label:'Plant Type', name:'plants_selector', type:'text'},
        {label:'Category', name:'category', type:'text'},
        {label:'Tehsil', name:'tehsil_selector', type:'text'},
        {label:'Population', name:'population_count', type:'number'}
      ];

      let inner = '';
      fields.forEach(f => {
        const val = data[f.name] || '';
        inner += `<div class="mb-2"><label class="form-label">${f.label}</label>
                  <input class="form-control" name="${f.name}" value="${val}" type="${f.type}"></div>`;
      });

      inner += `<div class="mb-2"><label class="form-label">Attachment</label>
                <input type="file" name="attachment" class="form-control"></div>`;

      inner += `<button class="btn btn-success">Save Changes</button>`;
      form.innerHTML = inner;

      const container = document.getElementById('updateContent');
      container.innerHTML = '';
      container.appendChild(form);
      new bootstrap.Modal(document.getElementById('updateModal')).show();
    });
}
// END: Open update modal

// START: Grid utilities
function resetGrid(){
  document.querySelectorAll(".filter-input").forEach(input => input.value = "");
  document.querySelectorAll(".filter-select").forEach(select => select.value = "");
  filterTable();
  alert("Grid has been reset!");
}

function saveFilters(){
  let filters = {};
  document.querySelectorAll(".filter-input, .filter-select").forEach(el => {
    filters[el.placeholder || el.name] = el.value;
  });
  localStorage.setItem("project_filters", JSON.stringify(filters));
  alert("Filters saved!");
}

function sortGrid(){
  let table = document.getElementById("projectTable").tBodies[0];
  let rows = Array.from(table.rows);
  let sorted = rows.sort((a,b) => a.cells[3].innerText.localeCompare(b.cells[3].innerText));
  sorted.forEach(r => table.appendChild(r));
  alert("Table sorted by Name!");
}

function personalizeGrid(){
  alert("Personalization options will come here!");
}
// END: Grid utilities

// START: Filtering function
function filterTable(){
  const table = document.getElementById("projectTable");
  const rows = table.getElementsByTagName("tbody")[0].getElementsByTagName("tr");

  for (let row of rows){
    let show = true;
    let cells = row.getElementsByTagName("td");

    document.querySelectorAll(".filter-input").forEach((input, i) => {
      if (input.value && !cells[i+3].innerText.toLowerCase().includes(input.value.toLowerCase())){
        show = false;
      }
    });

    let selects = document.querySelectorAll(".filter-select");
    let fields = [4,5,6,7,11,12]; 
    selects.forEach((select, sIndex) => {
      if (select.value && cells[fields[sIndex]].innerText.trim() !== select.value){
        show = false;
      }
    });

    row.style.display = show ? "" : "none";
  }
}
// END: Filtering function
console.log("✅ map.js (full robust) loaded");

// -----------------------------
// 1) Data: Punjab hierarchy (match GeoJSON names exactly)
// -----------------------------
const punjabData = {
  "North": {
    "Rawalpindi": {
      "Rawalpindi": ["Rawalpindi Saddar", "Rawalpindi", "Rawalpindi Cantt", "Kahuta", "Taxila", "Kallar Syedan", "Gujar Khan"],
      "Attock": ["Attock", "Hasan Abdal", "Fateh Jang", "Jand", "Pindi Gheb", "Hazro"],
      "Murree": ["Murree", "Kotli Sattian"],
      "Chakwal": ["Chakwal", "Choa Saiden Shah", "Kallar Kahar"],
      "Jhelum": ["Jhelum", "Pind Dadan Khan", "Sohawa", "Dina"],
      "Talagang": ["Talagang", "Lawa"]
    },
    "Sargodha": {
      "Sargodha": ["Sargodha", "Shahpur", "Sillanwali", "Bhalwal", "Kot Momin", "Sahiwal", "Bhera"],
      "Khushab": ["Khushab", "Noorpur Thal", "Quaidabad", "Naushra", "Jauharabad"],
      "Mianwali": ["Mianwali", "Isa Khel", "Piplan"],
      "Bhakkar": ["Bhakkar", "Darya Khan", "Mankera", "Kalur Kot"]
    },
    "Gujranwala": {
      "Gujranwala": ["Gujranwala", "Gujranwala Saddar", "Kamoke", "Nowshera Virkan"],
      "Sialkot": ["Sialkot", "Daska", "Pasrur", "Sambrial"],
      "Narowal": ["Narowal", "Shakargarh", "Zafarwal"]
    },
    "Gujrat": {
      "Gujrat": ["Gujrat", "Kharian", "Sarai Alamgir", "Jalalpur Jattan", "Kunjah"],
      "Hafizabad": ["Hafizabad", "Pindi Bhattian"],
      "Mandi Bahuddin": ["Mandi Bahuddin", "Phalia", "Malakwal"],
      "Wazirabad": ["Wazirabad", "Alipur Chatha"]
    }
  },
  "Center": {
    "Lahore": {
      "Lahore": ["Lahore", "Raiwind", "Shalimar", "Lahore Cantt", "Model Town", "Allama Iqbal Town", "Nishtar Town", "Saddar", "Wahga", "Ravi Town"],
      "Kasur": ["Kasur", "Kot Radha Kishan", "Chunian", "Pattoki"],
      "Sheikhupura": ["Sheikhupura", "Ferozewala", "Muridke", "Sharaqpur", "Safdarabad"],
      "Nankana Sahib": ["Nankana Sahib", "Shahkot", "Sangla Hill"]
    },
    "Faisalabad": {
      "Faisalabad": ["Faisalabad", "Jaranwala", "Samundri", "Saddar", "Chak Jhumra", "Tandlianwala"],
      "Jhang": ["Jhang", "Shorkot", "Ahmad Pur Sial", "18-Hazari"],
      "Chiniot": ["Chiniot", "Lalian", "Bhowana"],
      "Toba Tek Singh": ["Toba Tek Singh", "Gojra", "Kamalia", "Pir Mahal"]
    },
    "Sahiwal": {
      "Sahiwal": ["Sahiwal", "Chichawatni"],
      "Pakpattan": ["Pakpattan", "Arifwala"],
      "Okara": ["Okara", "Renala Khurd", "Depalpur"]
    }
  },
  "South": {
    "Multan": {
      "Multan": ["Multan", "Shujabad", "Multan Saddar", "Jalalpur Pirwala"],
      "Vehari": ["Vehari", "Burewala", "Mailsi"],
      "Lodhran": ["Lodhran", "Dunyapur", "Karor Pacca"],
      "Khanewal": ["Khanewal", "Mian Channu", "Kabirwala", "Jahanian"]
    },
    "Bahawalpur": {
      "Bahawalpur": ["Bahawalpur", "Hasilpur", "Bahawalpur Saddar", "Ahmadpur East", "Yazman", "Khairpur Tamewali"],
      "Rahim Yar Khan": ["Rahim Yar Khan", "Sadiqabad", "Liaqatpur", "Khanpur"],
      "Bahawalnagar": ["Bahawalnagar", "Fort Abbas", "Chishtian", "Haroonabad", "Minchinabad"]
    },
    "Dera Ghazi Khan": {
      "DG Khan": ["DG Khan", "Koh Chutta"],
      "Taunsa": ["Taunsa", "Vehora", "Koh-e-Suleman"],
      "Rajanpur": ["Rajanpur", "Jampur", "Rojhan"],
      "Layyah": ["Layyah", "Karor Lal Esan", "Choubara"],
      "Muzaffargarh": ["Muzaffargarh", "Alipur", "Jatoi"],
      "Kot Addu": ["Kot Addu", "Chowhar Shaheed"]
    }
  }
};

// -----------------------------
// 2) Dropdown Elements
// -----------------------------
const zoneSelect = document.getElementById("zoneFilter");
const divisionSelect = document.getElementById("divisionFilter");
const districtSelect = document.getElementById("districtFilter");
const tehsilSelect = document.getElementById("tehsilFilter");

// -----------------------------
// 3) Initialize Map
// -----------------------------
const map = L.map("map").setView([31.5, 72.5], 7);
L.tileLayer("https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png", {
  maxZoom: 18,
  attribution: "© OpenStreetMap contributors"
}).addTo(map);

// -----------------------------
// 4) Layer Groups
// -----------------------------
const zoneLayer = L.layerGroup().addTo(map);
const divisionLayer = L.layerGroup().addTo(map);
const districtLayer = L.layerGroup().addTo(map);
const tehsilLayer = L.layerGroup().addTo(map);

// -----------------------------
// 5) Load GeoJSONs
// -----------------------------
let zoneGeo = {}, divisionGeo = {}, districtGeo = {}, tehsilGeo = {};

Promise.allSettled([
  fetch("/static/geo/north.geojson").then(r => r.json()),
  fetch("/static/geo/center.geojson").then(r => r.json()),
  fetch("/static/geo/south.geojson").then(r => r.json()),
  fetch("/static/geo/punjab_division_boundary.geojson").then(r => r.json()),
  fetch("/static/geo/punjab_district_boundary.geojson").then(r => r.json()),
  fetch("/static/geo/punjab_tehsil_boundary.geojson").then(r => r.json())
]).then(results => {
  ["North","Center","South"].forEach((z,i) => {
    if(results[i].status === "fulfilled") zoneGeo[z] = results[i].value;
    else console.warn(`⚠️ Zone GeoJSON ${z} failed:`, results[i].reason);
  });
  if(results[3].status === "fulfilled") divisionGeo = results[3].value;
  if(results[4].status === "fulfilled") districtGeo = results[4].value;
  if(results[5].status === "fulfilled") tehsilGeo = results[5].value;

  
});

// -----------------------------
// 6) Populate Zones
// -----------------------------
function populateZones() {
  zoneSelect.innerHTML = '<option value="">Select Zone</option>';
  Object.keys(punjabData).forEach(z => {
    const opt = document.createElement("option");
    opt.value = z;
    opt.text = z;
    zoneSelect.appendChild(opt);
  });
}

// -----------------------------
// 7) Normalization / Matching Helper
// -----------------------------
// function normalize(name) {
//   if(!name) return "";
//   return name.toString().toLowerCase()
//              .replace(/\s+(division|district|city|tehsil)$/i, "")
//              .replace(/-/g, " ")
//              .trim();
// }

// function highlightLayer(data, nameKey, selectedName, layerGroup, color) {
//   layerGroup.clearLayers();
//   if (!data || !selectedName) return;

//   const match = data.features.filter(f => normalize(f.properties[nameKey]) === normalize(selectedName));

//   if (match.length === 0) {
//     console.warn(`⚠️ No match for "${selectedName}" in ${nameKey}`);
//     return;
//   }

//   L.geoJSON(match, {
//     style: { color, weight: 3, fillOpacity: 0.4 },
//     onEachFeature: (f, l) => l.bindTooltip(f.properties[nameKey])
//   }).addTo(layerGroup);
// }

function normalize(name) {
  if(!name) return "";
  return name.toString().toLowerCase()
             .replace(/\s+(division|district|city|tehsil)$/i, "")
             .replace(/-/g, " ")
             .trim();
}

function highlightLayer(data, nameKey, selectedName, layerGroup, color) {
  layerGroup.clearLayers();
  if (!data || !selectedName) return;

  // Robust matching: check all properties if the provided nameKey doesn't match.
  const sel = normalize(selectedName);

  const match = (data.features || []).filter(f => {
    if(!f || !f.properties) return false;
    // try the explicit key first (if exists)
    if(nameKey && f.properties[nameKey] && normalize(f.properties[nameKey]) === sel) return true;
    // otherwise try any property value
    return Object.values(f.properties).some(v => normalize(v) === sel);
  });

  if (match.length === 0) {
    // Helpful debug: list a few property keys from the first feature to diagnose mapping issues
    const sampleKeys = data.features && data.features[0] && Object.keys(data.features[0].properties || {}).slice(0,6);
    console.warn(`⚠️ No match for "${selectedName}" in ${nameKey}. Example property keys:`, sampleKeys);
    return;
  }

  L.geoJSON(match, {
    style: { color, weight: 3, fillOpacity: 0.4 },
    onEachFeature: (f, l) => {
      // try to find a good label property to show
      const label = (nameKey && f.properties[nameKey]) ? f.properties[nameKey]
                    : (Object.values(f.properties).find(v => normalize(v) === sel) || Object.values(f.properties)[0]);
      l.bindTooltip(label);
    }
  }).addTo(layerGroup);
}

// -----------------------------
// 8) Dropdown Events
// -----------------------------
zoneSelect.addEventListener("change", () => {
  const zone = zoneSelect.value;
  divisionSelect.innerHTML = '<option value="">Select Division</option>';
  districtSelect.innerHTML = '<option value="">Select District</option>';
  tehsilSelect.innerHTML = '<option value="">Select Tehsil</option>';
  divisionLayer.clearLayers();
  districtLayer.clearLayers();
  tehsilLayer.clearLayers();
  zoneLayer.clearLayers();

  if(!zone) return;

  Object.keys(punjabData[zone]).forEach(d => {
    const opt = document.createElement("option");
    opt.value = d;
    opt.text = d;
    divisionSelect.appendChild(opt);
  });

  if(zoneGeo[zone]) {
    L.geoJSON(zoneGeo[zone], {
      style: { color: "#17a2b8", weight: 2, fillOpacity: 0.15 }
    }).addTo(zoneLayer);
  }
});

divisionSelect.addEventListener("change", () => {
  const zone = zoneSelect.value;
  const division = divisionSelect.value;
  districtSelect.innerHTML = '<option value="">Select District</option>';
  tehsilSelect.innerHTML = '<option value="">Select Tehsil</option>';
  districtLayer.clearLayers();
  tehsilLayer.clearLayers();
  if(!division) return;

  Object.keys(punjabData[zone][division]).forEach(d => {
    const opt = document.createElement("option");
    opt.value = d;
    opt.text = d;
    districtSelect.appendChild(opt);
  });

  highlightLayer(divisionGeo, "DIVISION_NAME", division, divisionLayer, "#007bff");
});

districtSelect.addEventListener("change", () => {
  const zone = zoneSelect.value;
  const division = divisionSelect.value;
  const district = districtSelect.value;
  tehsilSelect.innerHTML = '<option value="">Select Tehsil</option>';
  tehsilLayer.clearLayers();
  if(!district) return;

  highlightLayer(districtGeo, "DISTRICT_NAME", district, districtLayer, "#28a745");

  // Populate Tehsils
  punjabData[zone][division][district].forEach(t => {
    const opt = document.createElement("option");
    opt.value = t;
    opt.text = t;
    tehsilSelect.appendChild(opt);
  });
});

tehsilSelect.addEventListener("change", () => {
  const tehsil = tehsilSelect.value;
  if(!tehsil) return;
  highlightLayer(tehsilGeo, "TEHSIL_NAME", tehsil, tehsilLayer, "#fd7e14");
});

console.log("🌍 Multi-zone hierarchical map fully initialized with robust matching!");
