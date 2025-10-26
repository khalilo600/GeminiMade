document.addEventListener('DOMContentLoaded', () => {
    console.log("Blog Template loaded!");

    // You can add interactive elements here, for example:
    // - Dynamic loading of blog posts (if using an API)
    // - Search functionality for posts
    // - Comment section interactions

    // Example: Simple alert on read more click
    document.querySelectorAll('.read-more').forEach(button => {
        button.addEventListener('click', (e) => {
            e.preventDefault();
            alert("Reading more about this post! (Placeholder)");
        });
    });
});