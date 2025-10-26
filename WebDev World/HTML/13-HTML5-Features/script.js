document.addEventListener('DOMContentLoaded', () => {
    console.log("HTML5 Features script loaded.");

    // Canvas demonstration
    const canvas = document.getElementById('myCanvas');
    if (canvas.getContext) {
        const ctx = canvas.getContext('2d');

        // Draw a rectangle
        ctx.fillStyle = 'rgb(200, 0, 0)';
        ctx.fillRect(10, 10, 50, 50);

        // Draw a blue rectangle
        ctx.fillStyle = 'rgba(0, 0, 200, 0.5)';
        ctx.fillRect(30, 30, 50, 50);

        // Draw a path
        ctx.beginPath();
        ctx.moveTo(100, 100);
        ctx.lineTo(150, 50);
        ctx.lineTo(200, 100);
        ctx.closePath();
        ctx.strokeStyle = 'green';
        ctx.lineWidth = 3;
        ctx.stroke();

        // Draw a circle
        ctx.beginPath();
        ctx.arc(250, 100, 40, 0, Math.PI * 2, true);
        ctx.fillStyle = 'purple';
        ctx.fill();
    }
});