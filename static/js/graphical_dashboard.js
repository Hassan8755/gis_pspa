// Zone-wise Project Status Charts with Percentage Representation
let zoneCharts = {
  north: {completed:null, inprogress:null, cancelled:null},
  center: {completed:null, inprogress:null, cancelled:null},
  south: {completed:null, inprogress:null, cancelled:null}
};

async function loadZoneCharts() {
  const status = document.getElementById("statusFilter").value;
  const zoneFilter = document.getElementById("zoneFilter").value;

  const res = await fetch(`/get_graph_data?status=${status}&zone=${zoneFilter}`);
  const data = await res.json();

  const zones = ["north","center","south"];
  const statusTypes = ["completed","inprogress","cancelled"];
  const colors = {completed:"#28a745", inprogress:"#ffc107", cancelled:"#dc3545"};

  zones.forEach(zone => {
    statusTypes.forEach(st => {
      const canvasId = zone + st.charAt(0).toUpperCase() + st.slice(1) + "Chart";
      const ctx = document.getElementById(canvasId).getContext("2d");

      const districtLabels = Object.keys(data[zone] || {});
      const values = districtLabels.map(d => data[zone][d][st]);
      const percentages = values.map(v => ((v / totalProjects) * 100).toFixed(1)); // ✅ calculate %

      // destroy old chart if exists
      if (zoneCharts[zone][st]) zoneCharts[zone][st].destroy();

      zoneCharts[zone][st] = new Chart(ctx, {
        type: "bar",
        data: {
          labels: districtLabels,
          datasets: [{
            label: `${st.charAt(0).toUpperCase() + st.slice(1)} (%)`,
            data: percentages,
            backgroundColor: colors[st]
          }]
        },
        options: {
          indexAxis: 'y',
          responsive: true,
          plugins: {
            legend: { display: false },
            tooltip: {
              callbacks: {
                label: function(context) {
                  const rawValue = values[context.dataIndex];
                  return `Count: ${rawValue} (${context.formattedValue}%)`;
                }
              }
            }
          },
          scales: {
            x: {
              beginAtZero: true,
              max: 100,
              title: { display: true, text: "Percentage (%)" },
              grid: { color: "rgba(0,0,0,0.05)" },
              ticks: { color: "#333", font: { size: 12 } }
            },
            y: {
              ticks: { color: "#555", font: { size: 12 } }
            }
          }
        }
      });
    });
  });
}

document.getElementById("statusFilter").addEventListener("change", loadZoneCharts);
document.getElementById("zoneFilter").addEventListener("change", loadZoneCharts);
loadZoneCharts();