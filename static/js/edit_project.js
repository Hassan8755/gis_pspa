document.addEventListener("DOMContentLoaded", function () {
    // -------------------------------
    // DOM Elements
    // -------------------------------
    const civil = document.getElementById("civilWork");
    const elec = document.getElementById("electricity");
    const markBtn = document.getElementById("markCompleted");
    const saveBtn = document.getElementById("saveBtn");
    const workOrderInput = document.getElementById("workOrderDate");
    const warning = document.getElementById("editWarning");
    const statusSelect = document.getElementById("projectStatus");

    // -------------------------------
    
    markBtn.addEventListener("click", function () {
    if (confirm("Do you want to mark this project as Completed?")) {
        statusSelect.value = "Completed";
        document.querySelector("form").submit();
    }
});


    // -------------------------------
    // 3️⃣ 1 Month Edit Time Restriction
    // -------------------------------
    if (workOrderInput?.value) {
        const workDate = new Date(workOrderInput.value);
        const today = new Date();
        const diffInDays = (today - workDate) / (1000 * 60 * 60 * 24);

        if (diffInDays > 31) {
            saveBtn.disabled = true;
            markBtn.disabled = true;
            warning.style.display = "block";
        }
    }
});

// -------------------------------
// Electricity Connection Code
// -------------------------------
const TOTAL_ELECTRIC = 5;
const electricChecks = document.querySelectorAll('.electricCheck');
const electricTotal = document.getElementById('electricTotal');

function updateElectricTotal() {
    let total = 0;
    electricChecks.forEach(cb => {
        if (cb.checked) {
            const weight = parseFloat(cb.dataset.percent);
            total += (weight / 100) * TOTAL_ELECTRIC;
        }
    });
    electricTotal.textContent = total.toFixed(2) + '%';
}

electricChecks.forEach(cb =>
    cb.addEventListener('change', updateElectricTotal)
);

updateElectricTotal(); // init

// -------------------------------
// Civil Work Code
// -------------------------------
const TOTAL_CIVIL = 55; // Total Civil Work %
const checkboxes = document.querySelectorAll('.civilCheck');
const totalDisplay = document.getElementById('civilTotal');

function updateCivilTotal() {
    let total = 0;
    checkboxes.forEach(cb => {
        const weight = parseFloat(cb.dataset.percent);
        if(cb.checked) total += weight;
    });
    const totalRelative = (total / 100 * TOTAL_CIVIL).toFixed(2);
    totalDisplay.textContent = totalRelative + '%';
}

checkboxes.forEach(cb => cb.addEventListener('change', updateCivilTotal));

// Initialize on page load
updateCivilTotal();


// fwp code start


// cluster progress code start


document.addEventListener("DOMContentLoaded", function () {

    const categoryInput = document.getElementById("categorySelect");
    const standaloneDiv = document.getElementById("standaloneProgress");
    const clusterDiv = document.getElementById("clusterProgress");
    const clusterTotalDisplay = document.getElementById("clusterTotal");

    if (!categoryInput || !standaloneDiv || !clusterDiv || !clusterTotalDisplay) return;

    function updateClusterTotal() {
        let total = 0;
        const clusterChecks = clusterDiv.querySelectorAll(".clusterCheck");
        clusterChecks.forEach(cb => {
            if (cb.checked) total += parseFloat(cb.dataset.percent) || 0;
        });
        clusterTotalDisplay.textContent = total.toFixed(2) + "%";
    }

    function toggleProgress() {
        const category = categoryInput.value.trim().toLowerCase();

        if (category === "cluster") {
            clusterDiv.style.display = "block";
            standaloneDiv.style.display = "none";

            // Attach event listeners to cluster checkboxes
            const clusterChecks = clusterDiv.querySelectorAll(".clusterCheck");
            clusterChecks.forEach(cb => cb.addEventListener("change", updateClusterTotal));

            // Initial calculation
            updateClusterTotal();

        } else if (category === "stand alone") {
            standaloneDiv.style.display = "block";
            clusterDiv.style.display = "none";
        } else {
            // default safety
            standaloneDiv.style.display = "block";
            clusterDiv.style.display = "none";
        }
    }

    // Run on page load
    toggleProgress();

    // Run whenever category changes
    categoryInput.addEventListener("change", toggleProgress);

});

// cluster progress code
