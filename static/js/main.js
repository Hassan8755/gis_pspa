// ===============================
// PSPA Dashboard - main.js
// ===============================

console.log("main.js loaded successfully!");

// ===============================
// Service Worker registration
// (SW works only on https OR localhost)
// ===============================
if ("serviceWorker" in navigator) {
  const isLocalhost =
    location.hostname === "localhost" ||
    location.hostname === "127.0.0.1";

  if (location.protocol === "https:" || isLocalhost) {
    navigator.serviceWorker.register("/service-worker.js")
      .then((reg) => console.log("Service Worker registered:", reg.scope))
      .catch((err) => console.log("Service Worker registration failed:", err));
  } else {
    console.warn("⚠️ Service worker skipped (needs https or localhost)");
  }
}

// ===============================
// PWA install prompt handling
// ===============================
let deferredPrompt = null;

window.addEventListener("beforeinstallprompt", (e) => {
  e.preventDefault(); // Prevent automatic prompt
  deferredPrompt = e;

  console.log("PWA install available");

  const installBtn = document.getElementById("installBtn");
  if (!installBtn) return;

  installBtn.style.display = "block";

  // ✅ Avoid multiple click handlers if event fires again
  installBtn.onclick = async () => {
    if (!deferredPrompt) return;

    installBtn.style.display = "none";
    deferredPrompt.prompt();

    const { outcome } = await deferredPrompt.userChoice;
    console.log("User response to install:", outcome);

    deferredPrompt = null;
  };
});

// Optional: hide install button if app already installed
window.addEventListener("appinstalled", () => {
  console.log("✅ App installed");
  const installBtn = document.getElementById("installBtn");
  if (installBtn) installBtn.style.display = "none";
  deferredPrompt = null;
});

// ===============================
// Online/Offline detection
// ===============================
const statusEl = document.getElementById("status");

function updateOnlineStatus() {
  if (!statusEl) return; // ✅ avoid crash if element not on page

  if (navigator.onLine) {
    statusEl.textContent = "Status: Online";
    statusEl.style.backgroundColor = "#d4edda";
  } else {
    statusEl.textContent = "Status: Offline";
    statusEl.style.backgroundColor = "#f8d7da";
  }
}

updateOnlineStatus();
window.addEventListener("online", updateOnlineStatus);
window.addEventListener("offline", updateOnlineStatus);
