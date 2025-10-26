// This script demonstrates a best practice: deferring script execution.
// The 'defer' attribute in the script tag ensures this script runs after the HTML is parsed.

document.addEventListener('DOMContentLoaded', () => {
    console.log("HTML Best Practices script loaded and DOM fully parsed.");
    const performanceSection = document.getElementById('performance');
    if (performanceSection) {
        const p = document.createElement('p');
        p.textContent = "This message confirms the script ran after DOMContentLoaded, demonstrating good practice.";
        performanceSection.appendChild(p);
    }
});