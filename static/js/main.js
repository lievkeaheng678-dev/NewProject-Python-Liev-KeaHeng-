/** BBU Campus navigation and small interface enhancements. */
document.addEventListener('DOMContentLoaded', function () {
    const toggle = document.getElementById('sidebarToggle');
    const scrim = document.getElementById('sidebarScrim');
    const closeSidebar = function () { document.body.classList.remove('sidebar-open'); };

    if (toggle) {
        toggle.addEventListener('click', function () {
            document.body.classList.toggle('sidebar-open');
        });
    }
    if (scrim) scrim.addEventListener('click', closeSidebar);
    document.querySelectorAll('.sidebar-link').forEach(function (link) {
        link.addEventListener('click', closeSidebar);
    });

    // Keep Django's dismissible validation / feedback messages unobtrusive.
    document.querySelectorAll('.alert.alert-dismissible').forEach(function (alert) {
        window.setTimeout(function () {
            if (document.body.contains(alert)) {
                alert.style.transition = 'opacity .5s ease';
                alert.style.opacity = '0';
                window.setTimeout(function () { if (alert.parentNode) alert.remove(); }, 520);
            }
        }, 6500);
    });
});
