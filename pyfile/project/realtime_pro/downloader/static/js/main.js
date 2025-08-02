// Toggle password visibility
function togglePassword(id) {
    const field = document.getElementById(id);
    if (field.type === "password") {
        field.type = "text";
    } else {
        field.type = "password";
    }
}

// Confirm before deleting (used in admin panel or tools with delete options)
function confirmDelete() {
    return confirm("Are you sure you want to delete this?");
}

// Show selected file name
function showFileName(inputId, labelId) {
    const input = document.getElementById(inputId);
    const label = document.getElementById(labelId);
    input.addEventListener("change", () => {
        if (input.files.length > 0) {
            label.textContent = input.files[0].name;
        }
    });
}

// Auto-hide alert messages after 5 seconds
window.onload = function () {
    setTimeout(() => {
        const alerts = document.querySelectorAll(".alert, .success");
        alerts.forEach(alert => alert.style.display = "none");
    }, 5000);
};
