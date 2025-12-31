

// ✅ Delete Confirmation (Modal)
function confirmDelete(id) {
  document.getElementById("tempDeleteForm").action = "/delete_project/" + id + "/temporary";
  document.getElementById("permDeleteForm").action = "/delete_project/" + id + "/permanent";

  let modal = new bootstrap.Modal(document.getElementById('deleteModal'));
  modal.show();
}


// ✅ Table Filtering (Fixed with Status Filter) code start
document.addEventListener("DOMContentLoaded", function () {
  const table = document.getElementById("projectTable");
  const rows = table.querySelectorAll("tbody tr");
  const filters = document.querySelectorAll(".filter-input, .filter-select");

  function filterTable() {
    rows.forEach(row => {
      let show = true;
      let cells = row.getElementsByTagName("td");

      const nameFilter = filters[0].value.toLowerCase();
      const zoneFilter = filters[1].value;
      const divisionFilter = filters[2].value;
      const districtFilter = filters[3].value;
      const tehsilFilter = filters[4].value;
      const latFilter = filters[5].value.toLowerCase();
      const longFilter = filters[6].value.toLowerCase();
      const codeFilter = filters[7].value.toLowerCase();
      const categoryFilter = filters[8].value;
      const plantFilter = filters[9].value;
      const popFilter = filters[10].value.toLowerCase();
      const statusFilter = filters[11].value; // ✅ Added status filter

      if (nameFilter && !cells[4].innerText.toLowerCase().includes(nameFilter)) show = false;
      if (zoneFilter && cells[5].innerText.trim() !== zoneFilter) show = false;
      if (divisionFilter && cells[6].innerText.trim() !== divisionFilter) show = false;
      if (districtFilter && cells[7].innerText.trim() !== districtFilter) show = false;
      if (tehsilFilter && cells[8].innerText.trim() !== tehsilFilter) show = false;
      if (latFilter && !cells[9].innerText.toLowerCase().includes(latFilter)) show = false;
      if (longFilter && !cells[10].innerText.toLowerCase().includes(longFilter)) show = false;
      if (codeFilter && !cells[11].innerText.toLowerCase().includes(codeFilter)) show = false;
      if (categoryFilter && cells[12].innerText.trim() !== categoryFilter) show = false;
      if (plantFilter && cells[13].innerText.trim() !== plantFilter) show = false;
      if (popFilter && !cells[14].innerText.toLowerCase().includes(popFilter)) show = false;

      // ✅ Status Filter Condition
      if (statusFilter && cells[16].innerText.trim() !== statusFilter) show = false;

      row.style.display = show ? "" : "none";
    });
  }

  filters.forEach(f => f.addEventListener("input", filterTable));
  filters.forEach(f => f.addEventListener("change", filterTable));
});



document.addEventListener("DOMContentLoaded", function () {
  setTimeout(() => {
    const alerts = document.querySelectorAll(".alert");
    alerts.forEach(alert => {
      const bsAlert = new bootstrap.Alert(alert);
      bsAlert.close();
    });
  }, 5000);
});
// ✅ Table Filtering (Fixed with Status Filter) code end


// Select All Checkbox
  document.getElementById("selectAll").addEventListener("change", function() {
    document.querySelectorAll(".rowCheckbox").forEach(cb => cb.checked = this.checked);
  });

  // Bulk Delete
  document.getElementById("bulkDeleteBtn").addEventListener("click", function() {
    let selected = Array.from(document.querySelectorAll(".rowCheckbox:checked"))
                        .map(cb => cb.value);
    
    if (selected.length === 0) {
      alert("Please select at least one project to delete.");
      return;
    }

    if (!confirm(`Are you sure you want to delete ${selected.length} project(s) permanently?`)) return;

    let form = document.createElement("form");
    form.method = "POST";
    form.action = "{{ url_for('bulk_delete_projects') }}";

    selected.forEach(id => {
      let input = document.createElement("input");
      input.type = "hidden";
      input.name = "project_ids";
      input.value = id;
      form.appendChild(input);
    });

    document.body.appendChild(form);
    form.submit();
  });

  // Auto-dismiss alerts
  setTimeout(() => {
    document.querySelectorAll(".alert").forEach(alert => {
      const bsAlert = new bootstrap.Alert(alert);
      bsAlert.close();
    });
  }, 5000);


