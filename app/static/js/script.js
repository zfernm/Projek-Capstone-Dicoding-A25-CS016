// static/js/main.js
// =======================================================
// Script kecil untuk mempermanis UX TelcoAI
// - Auto-hide flash messages
// - Helper kecil lain jika dibutuhkan
// =======================================================

document.addEventListener("DOMContentLoaded", function () {
    // ============================================
    // AUTO-HIDE FLASH MESSAGES
    // ============================================
    const alerts = document.querySelectorAll(".alert");

    if (alerts.length > 0) {
        setTimeout(() => {
            alerts.forEach(alert => {
                // Tambahkan class fade-out manual
                alert.classList.remove("show");
                alert.classList.add("hide");

                // Remove element dari DOM setelah animasi
                setTimeout(() => {
                    if (alert && alert.parentNode) {
                        alert.parentNode.removeChild(alert);
                    }
                }, 400);
            });
        }, 4000); // 4 detik sebelum hilang otomatis
    }

    // ============================================
    // OPTIONAL: ENABLE BOOTSTRAP TOOLTIP (kalau dipakai)
    // ============================================
    if (typeof bootstrap !== "undefined") {
        const tooltipTriggerList = [].slice.call(
            document.querySelectorAll('[data-bs-toggle="tooltip"]')
        );
        tooltipTriggerList.forEach(function (tooltipTriggerEl) {
            new bootstrap.Tooltip(tooltipTriggerEl);
        });
    }
});
