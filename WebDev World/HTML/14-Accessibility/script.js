document.addEventListener('DOMContentLoaded', () => {
    console.log("HTML Accessibility script loaded.");

    const toggleButton = document.getElementById('toggleButton');
    const toggleContent = document.getElementById('toggleContent');

    toggleButton.addEventListener('click', () => {
        const isExpanded = toggleButton.getAttribute('aria-expanded') === 'true' || false;
        toggleButton.setAttribute('aria-expanded', !isExpanded);
        toggleContent.classList.toggle('hidden');
    });

    // Example for keyboard navigation (Skip to Main Content)
    const skipLink = document.querySelector('a[href="#main-content"]');
    if (skipLink) {
        skipLink.addEventListener('click', (e) => {
            e.preventDefault();
            document.getElementById('main-content').focus();
        });
    }
});