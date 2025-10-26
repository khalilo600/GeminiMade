document.addEventListener('DOMContentLoaded', () => {
    console.log("Interactive Resume loaded!");

    // You can add interactive elements here, for example:
    // - A button to toggle dark/light mode
    // - Animations on scroll
    // - A simple contact form submission (client-side validation)

    // Example: Simple console log for demonstration
    const sections = document.querySelectorAll('section');
    sections.forEach(section => {
        section.addEventListener('mouseover', () => {
            console.log(`Hovered over: ${section.id}`);
        });
    });
});