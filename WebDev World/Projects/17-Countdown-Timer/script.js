document.addEventListener('DOMContentLoaded', () => {
    const daysEl = document.getElementById('days');
    const hoursEl = document.getElementById('hours');
    const minutesEl = document.getElementById('minutes');
    const secondsEl = document.getElementById('seconds');
    const targetDateInput = document.getElementById('targetDateInput');
    const startTimerBtn = document.getElementById('startTimerBtn');
    const stopTimerBtn = document.getElementById('stopTimerBtn');
    const resetTimerBtn = document.getElementById('resetTimerBtn');
    const messageEl = document.getElementById('message');

    let countdownInterval;
    let targetDate;

    // Load saved target date from localStorage if available
    const savedTargetDate = localStorage.getItem('countdownTargetDate');
    if (savedTargetDate) {
        targetDate = new Date(savedTargetDate);
        targetDateInput.value = savedTargetDate.substring(0, 16); // Format for datetime-local input
        startCountdown();
    }

    function updateCountdown() {
        const now = new Date().getTime();
        const distance = targetDate - now;

        if (distance < 0) {
            clearInterval(countdownInterval);
            messageEl.textContent = 'Countdown Finished!';
            daysEl.textContent = '00';
            hoursEl.textContent = '00';
            minutesEl.textContent = '00';
            secondsEl.textContent = '00';
            localStorage.removeItem('countdownTargetDate');
            return;
        }

        const days = Math.floor(distance / (1000 * 60 * 60 * 24));
        const hours = Math.floor((distance % (1000 * 60 * 60 * 24)) / (1000 * 60 * 60));
        const minutes = Math.floor((distance % (1000 * 60 * 60)) / (1000 * 60));
        const seconds = Math.floor((distance % (1000 * 60)) / 1000);

        daysEl.textContent = String(days).padStart(2, '0');
        hoursEl.textContent = String(hours).padStart(2, '0');
        minutesEl.textContent = String(minutes).padStart(2, '0');
        secondsEl.textContent = String(seconds).padStart(2, '0');
        messageEl.textContent = '';
    }

    function startCountdown() {
        if (targetDateInput.value) {
            targetDate = new Date(targetDateInput.value).getTime();
            if (isNaN(targetDate)) {
                messageEl.textContent = 'Please enter a valid date and time.';
                return;
            }
            localStorage.setItem('countdownTargetDate', targetDateInput.value);
            clearInterval(countdownInterval);
            countdownInterval = setInterval(updateCountdown, 1000);
            updateCountdown(); // Initial call to display immediately
        } else {
            messageEl.textContent = 'Please select a target date and time.';
        }
    }

    function stopCountdown() {
        clearInterval(countdownInterval);
        messageEl.textContent = 'Timer Paused.';
    }

    function resetCountdown() {
        clearInterval(countdownInterval);
        daysEl.textContent = '00';
        hoursEl.textContent = '00';
        minutesEl.textContent = '00';
        secondsEl.textContent = '00';
        targetDateInput.value = '';
        messageEl.textContent = '';
        localStorage.removeItem('countdownTargetDate');
    }

    startTimerBtn.addEventListener('click', startCountdown);
    stopTimerBtn.addEventListener('click', stopCountdown);
    resetTimerBtn.addEventListener('click', resetCountdown);

    console.log("Countdown Timer loaded!");
});