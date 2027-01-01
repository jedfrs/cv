// Variable to store the selected language
let currentLang = localStorage.getItem('preferredLang') || 'es';

// Function to select language at the welcome screen
function selectLanguage(lang) {
    currentLang = lang;
    localStorage.setItem('preferredLang', lang);
    sessionStorage.setItem('langSelected', 'true'); // Flag to keep track of the language selection operation
    document.documentElement.lang = lang;

    // Fetch the content depending on the selected language
    const elements = document.querySelectorAll('[data-en][data-es]');
    elements.forEach(el => {
        el.textContent = el.getAttribute(`data-${lang}`);
    });

    // Update the navbar language button to display the alternative option
    const toggleBtn = document.getElementById('lang-toggle-btn');
    if (toggleBtn) {
        toggleBtn.textContent = lang === 'es' ? 'English' : 'Español';
    }

    // Display the main content after a language was selected
    const overlay = document.getElementById('language-overlay');
    const mainContent = document.getElementById('main-content');

    if (overlay && !overlay.classList.contains('fade-out')) {
        overlay.classList.add('fade-out');
        mainContent.classList.remove('opacity-0');
        initScrollReveal();
    }
}

// Self-explanatory. Toogle between the languages
function toggleLanguage() {
    const nextLang = currentLang === 'es' ? 'en' : 'es';
    selectLanguage(nextLang);
}

// Animations for the content on scroll
function initScrollReveal() {
    const reveals = document.querySelectorAll('.reveal');

    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('active');
            }
        });
    }, {
        threshold: 0.15
    });

    reveals.forEach(item => observer.observe(item));
}

document.addEventListener('DOMContentLoaded', () => {
    // Check if a language was already selected, load the content
    if (sessionStorage.getItem('langSelected') === 'true') {
        const overlay = document.getElementById('language-overlay');
        const mainContent = document.getElementById('main-content');
        
        if (overlay) {
            overlay.style.display = 'none';
            overlay.classList.add('fade-out');
        }
        if (mainContent) {
            mainContent.classList.remove('opacity-0');
        }
        
        selectLanguage(currentLang);
        initScrollReveal();
    }

    // Colapse the burger menu after clicking one of its links
    const navLinks = document.querySelectorAll('#portfolioNavbar .nav-link');
    const navbarCollapse = document.getElementById('portfolioNavbar');

    navLinks.forEach(link => {
        link.addEventListener('click', () => {
            if (navbarCollapse && navbarCollapse.classList.contains('show')) {
                const bsCollapse = bootstrap.Collapse.getInstance(navbarCollapse);
                if (bsCollapse) bsCollapse.hide();
            }
        });
    });
});