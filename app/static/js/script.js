
document.addEventListener("DOMContentLoaded", function () {

    // Mobile sidebar
    const menuToggle = document.getElementById("menuToggle");
    const sidebar = document.getElementById("sidebar");

    if (menuToggle && sidebar) {
        menuToggle.addEventListener("click", function () {
            sidebar.classList.toggle("active");

            menuToggle.setAttribute(
                "aria-expanded",
                sidebar.classList.contains("active")
            );
        });
    }

    const navLinks = document.querySelectorAll(".nav-link");

    navLinks.forEach(function (link) {
        link.addEventListener("click", function () {
            if (sidebar) sidebar.classList.remove("active");
            if (menuToggle) {
                menuToggle.setAttribute("aria-expanded", "false");
            }
        });
    });

    // Resume upload preview
    const resumeInput = document.getElementById("resume");
    const filePreview = document.getElementById("filePreview");
    const fileName = document.getElementById("fileName");
    const fileSize = document.getElementById("fileSize");

    
function displayFile(file) {

    if (!file) return;

    const extension = file.name.split(".").pop().toLowerCase();

    const allowed = ["pdf", "docx", "jpg", "jpeg", "png"];

    const maxSize = 500 * 1024; // 500 KB

    if (!allowed.includes(extension)) {
        alert("Please select PDF, DOCX, JPG, JPEG or PNG files.");
        resumeInput.value = "";
        filePreview.classList.remove("show");
        return;
    }

    if (file.size > maxSize) {
        alert("File size must not exceed 500 KB.");
        resumeInput.value = "";
        filePreview.classList.remove("show");
        return;
    }

    fileName.textContent = file.name;

    fileSize.textContent =
        (file.size / 1024).toFixed(2) + " KB";

    filePreview.classList.add("show");
}

           
        

        
    

    if (resumeInput && filePreview) {

        resumeInput.addEventListener("change", function () {
            displayFile(this.files[0]);
        });

        const dropzone = document.querySelector(".resume-dropzone");

        if (dropzone) {

            dropzone.addEventListener("dragover", function (event) {
                event.preventDefault();
                dropzone.classList.add("drag-over");
            });

            dropzone.addEventListener("dragleave", function () {
                dropzone.classList.remove("drag-over");
            });

            dropzone.addEventListener("drop", function (event) {
                event.preventDefault();
                dropzone.classList.remove("drag-over");

                const files = event.dataTransfer.files;

                if (files.length > 0) {
                    resumeInput.files = files;
                    displayFile(files[0]);
                }
            });
        }
    }

    // Job description character counter
    const jobDescription = document.getElementById("job_description");
    const characterCount = document.getElementById("characterCount");

    function updateCharacterCount() {
        if (jobDescription && characterCount) {
            characterCount.textContent =
                jobDescription.value.length + " characters";
        }
    }

    if (jobDescription) {
        jobDescription.addEventListener("input", updateCharacterCount);
        updateCharacterCount();
    }
  
    // ==========================================
    // TALENTIQ PWA INSTALLATION
    // ==========================================

    let deferredInstallPrompt = null;

    const installButton = document.getElementById("installTalentIQ");
    const installCard = document.getElementById("installCard");

    window.addEventListener("beforeinstallprompt", function (event) {
        event.preventDefault();

        deferredInstallPrompt = event;

        if (installCard) {
            installCard.style.display = "block";
        }
    });

    if (installButton) {
        installButton.addEventListener("click", async function () {

            if (deferredInstallPrompt) {

                deferredInstallPrompt.prompt();

                const choice = await deferredInstallPrompt.userChoice;

                if (choice.outcome === "accepted") {
                    console.log("TalentIQ installation accepted.");
                }

                deferredInstallPrompt = null;

            } else {
                alert(
                    "To install TalentIQ, open your browser menu and select 'Install app' or 'Add to Home Screen'."
                );
            }

        });
    }

    window.addEventListener("appinstalled", function () {
        if (installCard) {
            installCard.style.display = "none";
        }

        console.log("TalentIQ installed successfully!");
    });

});
