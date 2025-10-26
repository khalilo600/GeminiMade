document.addEventListener('DOMContentLoaded', () => {
    const musicContainer = document.querySelector('.player-container');
    const playBtn = document.getElementById('play');
    const prevBtn = document.getElementById('prev');
    const nextBtn = document.getElementById('next');
    const audio = document.getElementById('audio');
    const progress = document.getElementById('progress');
    const progressContainer = document.getElementById('progress-container');
    const title = document.getElementById('title');
    const artist = document.getElementById('artist');
    const currentTimeEl = document.getElementById('current-time');
    const durationEl = document.getElementById('duration');
    const img = document.querySelector('.img-container img');

    // Song list
    const songs = [
        {
            title: 'Hey',
            artist: 'Artist One',
            src: './music/hey.mp3', // Placeholder, user needs to add music files
            cover: 'https://via.placeholder.com/150/FF5733/FFFFFF?text=Album+Art+1'
        },
        {
            title: 'Summer',
            artist: 'Artist Two',
            src: './music/summer.mp3',
            cover: 'https://via.placeholder.com/150/33FF57/FFFFFF?text=Album+Art+2'
        },
        {
            title: 'Ukulele',
            artist: 'Artist Three',
            src: './music/ukulele.mp3',
            cover: 'https://via.placeholder.com/150/3357FF/FFFFFF?text=Album+Art+3'
        }
    ];

    let songIndex = 0;

    // Load song initially
    loadSong(songs[songIndex]);

    function loadSong(song) {
        title.textContent = song.title;
        artist.textContent = song.artist;
        audio.src = song.src;
        img.src = song.cover;
    }

    function playSong() {
        musicContainer.classList.add('play');
        playBtn.querySelector('i.fas').classList.remove('fa-play');
        playBtn.querySelector('i.fas').classList.add('fa-pause');
        audio.play();
    }

    function pauseSong() {
        musicContainer.classList.remove('play');
        playBtn.querySelector('i.fas').classList.add('fa-play');
        playBtn.querySelector('i.fas').classList.remove('fa-pause');
        audio.pause();
    }

    function prevSong() {
        songIndex--;
        if (songIndex < 0) {
            songIndex = songs.length - 1;
        }
        loadSong(songs[songIndex]);
        playSong();
    }

    function nextSong() {
        songIndex++;
        if (songIndex > songs.length - 1) {
            songIndex = 0;
        }
        loadSong(songs[songIndex]);
        playSong();
    }

    function updateProgress(e) {
        const { duration, currentTime } = e.srcElement;
        const progressPercent = (currentTime / duration) * 100;
        progress.style.width = `${progressPercent}%`;

        // Calculate display for time
        let minutes = Math.floor(currentTime / 60);
        let seconds = Math.floor(currentTime % 60);
        if (seconds < 10) {
            seconds = `0${seconds}`;
        }
        currentTimeEl.textContent = `${minutes}:${seconds}`;

        let durMinutes = Math.floor(duration / 60);
        let durSeconds = Math.floor(duration % 60);
        if (durSeconds < 10) {
            durSeconds = `0${durSeconds}`;
        }
        if (durMinutes && durSeconds) { // Only show duration if it's available
            durationEl.textContent = `${durMinutes}:${durSeconds}`;
        }
    }

    function setProgress(e) {
        const width = this.clientWidth;
        const clickX = e.offsetX;
        const duration = audio.duration;
        audio.currentTime = (clickX / width) * duration;
    }

    // Event Listeners
    playBtn.addEventListener('click', () => {
        const isPlaying = musicContainer.classList.contains('play');
        if (isPlaying) {
            pauseSong();
        } else {
            playSong();
        }
    });

    prevBtn.addEventListener('click', prevSong);
    nextBtn.addEventListener('click', nextSong);

    audio.addEventListener('timeupdate', updateProgress);
    progressContainer.addEventListener('click', setProgress);
    audio.addEventListener('ended', nextSong);
});