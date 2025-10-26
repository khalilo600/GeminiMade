document.addEventListener('DOMContentLoaded', () => {
    const quoteText = document.getElementById('quoteText');
    const quoteAuthor = document.getElementById('quoteAuthor');
    const newQuoteBtn = document.getElementById('newQuoteBtn');
    const tweetQuoteBtn = document.getElementById('tweetQuote');

    const quotes = [
        {
            quote: "The only way to do great work is to love what you do.",
            author: "Steve Jobs"
        },
        {
            quote: "Innovation distinguishes between a leader and a follower.",
            author: "Steve Jobs"
        },
        {
            quote: "Your time is limited, don't waste it living someone else's life.",
            author: "Steve Jobs"
        },
        {
            quote: "Strive not to be a success, but rather to be of value.",
            author: "Albert Einstein"
        },
        {
            quote: "The mind is everything. What you think you become.",
            author: "Buddha"
        },
        {
            quote: "The best way to predict the future is to create it.",
            author: "Peter Drucker"
        }
    ];

    function getRandomQuote() {
        const randomIndex = Math.floor(Math.random() * quotes.length);
        return quotes[randomIndex];
    }

    function displayQuote() {
        const { quote, author } = getRandomQuote();
        quoteText.textContent = quote;
        quoteAuthor.textContent = `- ${author}`;

        // Update Tweet button link
        const tweetUrl = `https://twitter.com/intent/tweet?text="${quote}" - ${author}`;
        tweetQuoteBtn.setAttribute('href', tweetUrl);
    }

    newQuoteBtn.addEventListener('click', displayQuote);

    // Display an initial quote when the page loads
    displayQuote();

    console.log("Random Quote Generator loaded!");
});