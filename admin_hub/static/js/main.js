// --- Dark/Light mode toggle ---
document.addEventListener('DOMContentLoaded', function () {
    const modeToggle = document.getElementById('modeToggle');
    // Check localStorage for mode
    if (localStorage.getItem('mode') === 'dark') {
        document.body.classList.add('dark-mode');
        modeToggle.innerHTML = '<i class="fa fa-sun"></i>';
    }
    modeToggle.addEventListener('click', function () {
        document.body.classList.toggle('dark-mode');
        if (document.body.classList.contains('dark-mode')) {
            localStorage.setItem('mode', 'dark');
            modeToggle.innerHTML = '<i class="fa fa-sun"></i>';
        } else {
            localStorage.setItem('mode', 'light');
            modeToggle.innerHTML = '<i class="fa fa-moon"></i>';
        }
    });
});

// --- Welcome Animation ---
window.onload = function () {
    const el = document.querySelector('.welcome-animation');
    if (el) {
        el.style.opacity = 0;
        setTimeout(() => {
            el.style.opacity = 1;
            el.style.transition = 'opacity 1.3s cubic-bezier(.77,0,.175,1)';
        }, 300);
    }
};