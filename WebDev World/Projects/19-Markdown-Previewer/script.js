document.addEventListener('DOMContentLoaded', () => {
    const markdownInput = document.getElementById('markdownInput');
    const previewArea = document.getElementById('previewArea');

    // Function to update the preview
    function updatePreview() {
        const markdownText = markdownInput.value;
        // Use marked.js to convert markdown to HTML
        previewArea.innerHTML = marked.parse(markdownText);
    }

    // Event listener for input changes
    markdownInput.addEventListener('input', updatePreview);

    // Initial preview update
    updatePreview();

    console.log("Markdown Previewer loaded!");
});