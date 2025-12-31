// // imges code start
// let selectedFiles = []; // File objects

// const attachmentsInput = document.getElementById('attachmentsInput');
// const previewList = document.getElementById('attachmentsPreview');
// const form = document.getElementById('addProjectForm');

// function renderPreview() {
//   previewList.innerHTML = '';
//   selectedFiles.forEach((file, idx) => {
//     const li = document.createElement('li');
//     li.className = 'list-group-item d-flex justify-content-between align-items-center';

//     // show thumbnail + name (thumbnail optional)
//     const left = document.createElement('div');
//     left.style.display = 'flex';
//     left.style.alignItems = 'center';
//     const img = document.createElement('img');
//     img.style.width = '48px';
//     img.style.height = '48px';
//     img.style.objectFit = 'cover';
//     img.style.marginRight = '10px';
//     img.alt = file.name;

//     // create object URL for preview
//     img.src = URL.createObjectURL(file);
//     left.appendChild(img);

//     const name = document.createElement('span');
//     name.textContent = file.name;
//     left.appendChild(name);
//     li.appendChild(left);

//     const right = document.createElement('div');

//     const removeBtn = document.createElement('button');
//     removeBtn.type = 'button';
//     removeBtn.className = 'btn btn-sm btn-danger';
//     removeBtn.textContent = 'Remove';
//     removeBtn.onclick = () => {
//       // revoke objectURL
//       URL.revokeObjectURL(img.src);
//       selectedFiles.splice(idx, 1);
//       renderPreview();
//     };

//     right.appendChild(removeBtn);
//     li.appendChild(right);

//     previewList.appendChild(li);
//   });
// }

// attachmentsInput.addEventListener('change', function(e) {
//   const files = Array.from(e.target.files);
//   for (const file of files) {
//     if (selectedFiles.length >= 5) { alert("You can only upload a maximum of 5 images."); break; }
//     if (!selectedFiles.some(f => f.name === file.name && f.size === file.size)) { selectedFiles.push(file); }
//   }
//   renderPreview();
//   attachmentsInput.value = '';
// });

// form.addEventListener('submit', function(e) {
//   e.preventDefault();
//   if (selectedFiles.length > 5) { alert("You can only upload up to 5 images."); return; }

//   const submitBtn = form.querySelector('button[type="submit"]');
//   submitBtn.disabled = true;
//   submitBtn.innerHTML = 'Submitting...';

//   const formData = new FormData(form);
//   selectedFiles.forEach(file => formData.append('attachments', file));

//   fetch(form.action, { method: 'POST', body: formData, credentials: 'same-origin' })
//     .then(res => { 
//       if(res.redirected){ window.location.href=res.url; return; } 
//       window.location.href="{{ url_for('add_project_summary') }}"; 
//     })
//     .catch(err => { 
//       console.error("Upload error:", err); 
//       alert("Error submitting form."); 
//       submitBtn.disabled=false; 
//       submitBtn.innerHTML='<i class="fa-solid fa-paper-plane me-1"></i>Submit Project'; 
//     });
// });



const MAX_IMAGES = 3;
const MAX_FILE_SIZE = 1 * 1024 * 1024; // 1MB

let selectedFiles = [];
const attachmentsInput = document.getElementById('attachmentsInput');
const previewList = document.getElementById('attachmentsPreview');
const form = document.getElementById('addProjectForm');

// Render previews
function renderPreview() {
    previewList.innerHTML = '';
    selectedFiles.forEach((file, idx) => {
        const li = document.createElement('li');
        li.className = 'list-group-item d-flex justify-content-between align-items-center';

        const left = document.createElement('div');
        left.style.display = 'flex';
        left.style.alignItems = 'center';

        const img = document.createElement('img');
        img.src = URL.createObjectURL(file);
        img.style.width = '48px';
        img.style.height = '48px';
        img.style.objectFit = 'cover';
        img.style.marginRight = '10px';
        img.alt = file.name;
        left.appendChild(img);

        const name = document.createElement('span');
        const sizeKB = (file.size / 1024).toFixed(1);
        name.textContent = `${file.name} (${sizeKB} KB)`;
        left.appendChild(name);
        li.appendChild(left);

        const removeBtn = document.createElement('button');
        removeBtn.type = 'button';
        removeBtn.className = 'btn btn-sm btn-danger';
        removeBtn.textContent = 'Remove';
        removeBtn.onclick = () => {
            URL.revokeObjectURL(img.src);
            selectedFiles.splice(idx, 1);
            renderPreview();
        };
        li.appendChild(removeBtn);

        previewList.appendChild(li);
    });
}

// File selection
attachmentsInput.addEventListener('change', e => {
    const files = Array.from(e.target.files);
    for (const file of files) {
        if (selectedFiles.length >= MAX_IMAGES) {
            alert(`⚠️ Maximum ${MAX_IMAGES} images allowed.`);
            break;
        }
        if (!selectedFiles.some(f => f.name === file.name && f.size === file.size)) {
            selectedFiles.push(file);
        }
    }
    renderPreview();
    attachmentsInput.value = '';
});

// Submit form
form.addEventListener('submit', async e => {
    e.preventDefault();

    const submitBtn = form.querySelector('button[type="submit"]');
    submitBtn.disabled = true;
    submitBtn.innerHTML = 'Submitting...';

    const formData = new FormData(form);

    // Automatically resize images > 1MB
    for (const file of selectedFiles) {
        if (file.size > MAX_FILE_SIZE) {
            const resizedFile = await resizeImage(file, 1200, MAX_FILE_SIZE);
            formData.append('attachments', resizedFile, file.name);
        } else {
            formData.append('attachments', file);
        }
    }

    fetch(form.action, { method: 'POST', body: formData, credentials: 'same-origin' })
        .then(res => {
            if (res.redirected) window.location.href = res.url;
        })
        .catch(err => {
            console.error("Upload error:", err);
            alert("Error submitting form.");
            submitBtn.disabled = false;
            submitBtn.innerHTML = 'Submit Project';
        });
});

// Resize function using canvas
function resizeImage(file, maxDimension, maxSize) {
    return new Promise((resolve) => {
        const img = new Image();
        img.src = URL.createObjectURL(file);
        img.onload = () => {
            let { width, height } = img;
            if (width > maxDimension || height > maxDimension) {
                const scale = Math.min(maxDimension / width, maxDimension / height);
                width = width * scale;
                height = height * scale;
            }

            const canvas = document.createElement('canvas');
            canvas.width = width;
            canvas.height = height;
            const ctx = canvas.getContext('2d');
            ctx.drawImage(img, 0, 0, width, height);

            canvas.toBlob(blob => {
                if (blob.size > maxSize) {
                    // compress further if still too big
                    canvas.toBlob(blob2 => resolve(new File([blob2], file.name, { type: file.type })), file.type, 0.8);
                } else {
                    resolve(new File([blob], file.name, { type: file.type }));
                }
            }, file.type, 0.85);
        };
    });
}


// imges code end

// GPS code start
const latitudeInput = document.getElementById("latitude");
const longitudeInput = document.getElementById("longitude");
const captureBtn = document.getElementById("captureLocationBtn");

captureBtn.addEventListener("click", function () {
  if (!navigator.geolocation) {
    alert("⚠️ Your device does not support GPS.");
    return;
  }

  navigator.geolocation.getCurrentPosition(
    function (position) {
      latitudeInput.value = position.coords.latitude.toFixed(6);
      longitudeInput.value = position.coords.longitude.toFixed(6);
      alert("✅ Location Captured Successfully!");
    },
    function (error) {
      alert("❌ Please enable GPS and allow location access.");
    },
    { enableHighAccuracy: true, timeout: 10000 }
  );
});

// GPS code start

// site name code start

document.addEventListener("DOMContentLoaded", function() {
    const tehsilSelect = document.getElementById("tehsilFilter");
    const siteSelect = document.getElementById("siteNameSelect");

    tehsilSelect.addEventListener("change", function() {
        const tehsil = this.value;

        // Clear previous options
        siteSelect.innerHTML = '<option value="">Loading...</option>';

        if(tehsil) {
            fetch(`/get_name_by_tehsil?tehsil=${tehsil}`)
            .then(response => response.json())
            .then(data => {
                siteSelect.innerHTML = '<option value="">Select Site</option>';
                data.forEach(site => {
                    const option = document.createElement("option");
                    option.value = site.name;
                    option.textContent = site.name;
                    siteSelect.appendChild(option);
                });
            })
            .catch(err => {
                console.error(err);
                siteSelect.innerHTML = '<option value="">Error loading sites</option>';
            });
        } else {
            siteSelect.innerHTML = '<option value="">Select Site</option>';
        }
    });
});

// site name code end