function createStars() {
    const c = document.getElementById('stars');
    for (let i = 0; i < 180; i++) {
        const s = document.createElement('div');
        s.className = 'star';
        const size = Math.random() * 2.5 + 0.8;
        s.style.width = size + 'px'; s.style.height = size + 'px';
        s.style.left = Math.random() * 100 + '%';
        s.style.top = Math.random() * 100 + '%';
        s.style.setProperty('--dur', (Math.random() * 4 + 2) + 's');
        s.style.setProperty('--delay', (Math.random() * 4) + 's');
        c.appendChild(s);
    }
}

function createBgHearts() {
    const c = document.getElementById('hearts-bg');
    const e = ['💖', '💕', '💗', '🌙', '✨', '💘', '🤍'];
    setInterval(() => {
        const h = document.createElement('div');
        h.className = 'bg-heart';
        h.textContent = e[Math.floor(Math.random() * e.length)];
        h.style.left = Math.random() * 100 + '%';
        h.style.fontSize = (Math.random() * 18 + 10) + 'px';
        h.style.animationDuration = (Math.random() * 8 + 8) + 's';
        c.appendChild(h);
        setTimeout(() => h.remove(), 17000);
    }, 700);
}

async function checkPassword() {
    const input = document.getElementById('password-input');
    const err = document.getElementById('error-msg');
    const pwd = input.value.trim();
    if (!pwd) { err.textContent = 'رمز رو وارد کن'; return; }
    err.textContent = '';
    
    try {
        const res = await fetch('/check-password', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ password: pwd }) });
        const data = await res.json();
        
        if (data.success) { 
            const audio = document.getElementById('bg-music');
            if (audio && !audio.paused) {
                sessionStorage.setItem('musicTime', audio.currentTime);
                sessionStorage.setItem('musicVolume', audio.volume);
                sessionStorage.setItem('musicWasPlaying', 'true');
                audio.pause(); 
            }
            window.location.href = data.redirect; 
        }
        else { err.textContent = data.message || 'رمز اشتباهه'; input.value = ''; input.focus(); }
    } catch (e) { err.textContent = 'خطا در ارتباط با سرور'; }
}

document.addEventListener('DOMContentLoaded', () => {
    createStars(); 
    createBgHearts();
    
    const input = document.getElementById('password-input');
    document.getElementById('unlock-btn').addEventListener('click', checkPassword);
    input.addEventListener('keypress', e => { if (e.key === 'Enter') checkPassword(); });
    input.focus();

    const audio = document.getElementById('bg-music');
    const playBtn = document.getElementById('play-pause-btn');
    const musicPlayer = document.getElementById('music-player');
    const musicTitle = document.querySelector('.music-title');
    const volumeSlider = document.getElementById('volume-slider');
    const volumeIcon = document.querySelector('.volume-icon');
    
    if (audio && playBtn && musicPlayer) {
        audio.volume = 0.5; 
        
        function togglePlay() {
            if (audio.paused) {
                let playPromise = audio.play();
                if (playPromise !== undefined) {
                    playPromise.then(() => {
                        playBtn.innerHTML = '❚❚'; 
                        playBtn.style.paddingLeft = '0'; 
                        if(musicTitle) musicTitle.textContent = 'Pause';
                    }).catch(err => { console.log("خطا در پخش:", err); });
                }
            } else {
                audio.pause();
                playBtn.innerHTML = '▶'; 
                playBtn.style.paddingLeft = '4px';
                if(musicTitle) musicTitle.textContent = 'Play Music';
            }
        }

        playBtn.addEventListener('click', (e) => { e.stopPropagation(); togglePlay(); });
        musicPlayer.addEventListener('click', (e) => { if(e.target !== playBtn && e.target !== volumeSlider && e.target !== volumeIcon) togglePlay(); });
        
        // اسلایدر صدا و آیکون
        if(volumeSlider) {
            volumeSlider.addEventListener('input', (e) => {
                e.stopPropagation(); 
                audio.volume = e.target.value;
                if(audio.volume === 0) {
                    if(volumeIcon) volumeIcon.textContent = '🔇';
                } else if(audio.volume < 0.5) {
                    if(volumeIcon) volumeIcon.textContent = '🔉';
                } else {
                    if(volumeIcon) volumeIcon.textContent = '🔊';
                }
            });
        }
        
        if(volumeIcon) {
            volumeIcon.addEventListener('click', (e) => {
                e.stopPropagation();
                if (audio.volume > 0) {
                    volumeIcon.dataset.oldVolume = audio.volume;
                    audio.volume = 0;
                    volumeSlider.value = 0;
                    volumeIcon.textContent = '🔇';
                } else {
                    let oldVol = volumeIcon.dataset.oldVolume || 0.5;
                    audio.volume = oldVol;
                    volumeSlider.value = oldVol;
                    volumeIcon.textContent = oldVol < 0.5 ? '🔉' : '🔊';
                }
            });
        }
    }
});