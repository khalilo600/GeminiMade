document.addEventListener('DOMContentLoaded', () => {
    console.log("Social Media Dashboard loaded!");

    // Placeholder for dynamic data updates
    // In a real application, this data would come from APIs

    const fbFollowers = document.getElementById('fb-followers');
    const fbLikes = document.getElementById('fb-likes');
    const twFollowers = document.getElementById('tw-followers');
    const twTweets = document.getElementById('tw-tweets');
    const igFollowers = document.getElementById('ig-followers');
    const igPosts = document.getElementById('ig-posts');
    const liConnections = document.getElementById('li-connections');
    const liPosts = document.getElementById('li-posts');

    // Example of updating data (can be randomized or fetched)
    function updateMetrics() {
        fbFollowers.textContent = (Math.floor(Math.random() * 10000) + 10000).toLocaleString();
        fbLikes.textContent = (Math.floor(Math.random() * 5000) + 5000).toLocaleString();
        twFollowers.textContent = (Math.floor(Math.random() * 8000) + 8000).toLocaleString();
        twTweets.textContent = (Math.floor(Math.random() * 3000) + 3000).toLocaleString();
        igFollowers.textContent = (Math.floor(Math.random() * 15000) + 20000).toLocaleString();
        igPosts.textContent = (Math.floor(Math.random() * 500) + 1000).toLocaleString();
        liConnections.textContent = (Math.floor(Math.random() * 500) + 1000).toLocaleString();
        liPosts.textContent = (Math.floor(Math.random() * 200) + 300).toLocaleString();
    }

    updateMetrics();
    // Update metrics every 10 seconds (for demonstration)
    // setInterval(updateMetrics, 10000);

    // Placeholder for recent activity updates
    const activityList = document.getElementById('activity-list');
    const activities = [
        { icon: 'fab fa-facebook', text: 'New comment on your post.' },
        { icon: 'fab fa-twitter', text: '@username mentioned you in a tweet.' },
        { icon: 'fab fa-instagram', text: 'New follower!' },
        { icon: 'fab fa-linkedin', text: 'John Doe viewed your profile.' },
        { icon: 'fab fa-facebook', text: 'Your post received 10 new likes.' },
        { icon: 'fab fa-twitter', text: 'You gained 5 new followers.' },
    ];

    function addRandomActivity() {
        const randomIndex = Math.floor(Math.random() * activities.length);
        const activity = activities[randomIndex];
        const listItem = document.createElement('li');
        listItem.innerHTML = `<i class="${activity.icon}"></i> ${activity.text}`;
        activityList.prepend(listItem); // Add to the beginning
        if (activityList.children.length > 6) { // Keep list short
            activityList.removeChild(activityList.lastChild);
        }
    }

    // Add a new random activity every 5 seconds (for demonstration)
    // setInterval(addRandomActivity, 5000);
});