// ===============================
// PSPA Dashboard - main.js
// ===============================

console.log("main.js loaded successfully!");

// ===============================
// Service Worker registration
// ===============================
if ("serviceWorker" in navigator) {
  navigator.serviceWorker.register("/service-worker.js")
    .then((reg) => {
      console.log("Service Worker registered:", reg.scope);
    })
    .catch((err) => {
      console.log("Service Worker registration failed:", err);
    });
}

// ===============================
// PWA install prompt handling
// ===============================
let deferredPrompt;

window.addEventListener("beforeinstallprompt", (e) => {
  e.preventDefault(); // Prevent automatic prompt
  deferredPrompt = e;
  console.log("PWA install available");

  const installBtn = document.getElementById("installBtn");
  if (installBtn) {
    installBtn.style.display = "block"; // Show button

    installBtn.addEventListener("click", async () => {
      installBtn.style.display = "none"; // Hide button
      deferredPrompt.prompt(); // Show install prompt

      const { outcome } = await deferredPrompt.userChoice;
      console.log("User response to install:", outcome);

      deferredPrompt = null; // Clear saved prompt
    });
  }
});

// ===============================
// Online/Offline detection
// ===============================
const statusEl = document.getElementById("status");

function updateOnlineStatus() {
  if (navigator.onLine) {
    statusEl.textContent = "Status: Online";
    statusEl.style.backgroundColor = "#d4edda"; // green
  } else {
    statusEl.textContent = "Status: Offline";
    statusEl.style.backgroundColor = "#f8d7da"; // red
  }
}

// Initial check
updateOnlineStatus();

// Listen for changes
window.addEventListener("online", updateOnlineStatus);
window.addEventListener("offline", updateOnlineStatus);
