
document.addEventListener('DOMContentLoaded', function () {

    const alerts = document.querySelectorAll('.alert');
    alerts.forEach(function (alert) {
        setTimeout(function () {
            alert.style.transition = 'opacity 0.5s ease';
            alert.style.opacity = '0';
            setTimeout(function () { alert.remove(); }, 500);
        }, 4000);
    });

    const rows = document.querySelectorAll('.table-row');
    rows.forEach(function (row) {
        row.addEventListener('mouseenter', function () {
            this.style.background = 'rgba(79,142,247,0.05)';
        });
        row.addEventListener('mouseleave', function () {
            this.style.background = '';
        });
    });

    const cards = document.querySelectorAll('.query-card, .cours-card, .stat-card');
    cards.forEach(function (card, index) {
        card.style.opacity = '0';
        card.style.transform = 'translateY(10px)';
        card.style.transition = 'opacity 0.3s ease, transform 0.3s ease';
        setTimeout(function () {
            card.style.opacity = '1';
            card.style.transform = 'translateY(0)';
        }, index * 60);
    });

    document.querySelectorAll('form[data-confirm]').forEach(function (form) {
        form.addEventListener('submit', function (e) {
            if (!confirm(this.dataset.confirm)) {
                e.preventDefault();
            }
        });
    });

    console.log('%c◈ JPA Demo — Exposé POO Applications', 'color:#4f8ef7;font-size:14px;font-weight:bold');
    console.log('%cConsole H2 → http://localhost:8080/h2-console', 'color:#8892a4;font-size:12px');
    console.log('%cJDBC URL   → jdbc:h2:mem:jpadb', 'color:#8892a4;font-size:12px');
});
