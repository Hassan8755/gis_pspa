// START: File upload + preview
document.addEventListener("DOMContentLoaded", function () {
    const dropArea = document.getElementById("dropArea");
    const fileInput = document.getElementById("attachmentInput");
    const preview = document.getElementById("preview");
  
    // 🔹 Highlight drop area on drag
    dropArea.addEventListener("dragover", (e) => {
      e.preventDefault();
      dropArea.classList.add("bg-light");
    });
  
    dropArea.addEventListener("dragleave", () => {
      dropArea.classList.remove("bg-light");
    });
  
    // 🔹 Handle drop
    dropArea.addEventListener("drop", (e) => {
      e.preventDefault();
      dropArea.classList.remove("bg-light");
      if (e.dataTransfer.files.length > 0) {
        fileInput.files = e.dataTransfer.files; // sync with input
        showPreview(e.dataTransfer.files[0]);
      }
    });
  
    // 🔹 Handle browse button
    fileInput.addEventListener("change", () => {
      if (fileInput.files.length > 0) {
        showPreview(fileInput.files[0]);
      }
    });
  
    // 🔹 Common preview function
    function showPreview(file) {
      const reader = new FileReader();
      reader.onload = (e) => {
        preview.src = e.target.result;
        preview.style.display = "block";
      };
      reader.readAsDataURL(file);
    }
  });
  // END: File upload + preview