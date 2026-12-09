import os

BASE = os.path.dirname(os.path.abspath(__file__))

# کدهای درست جاوااسکریپت با ایموجی‌های واقعی
js_script = r"""function createStars() {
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
    const e = ['\u{1F496}', '\u{1F495}', '\u{1F497}', '\u{1F319}', '\u2728', '\u{1F498}', '\u{1F90D}'];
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
        if (data.success) { window.location.href = data.redirect; }
        else { err.textContent = data.message || 'رمز اشتباهه'; input.value = ''; input.focus(); }
    } catch (e) { err.textContent = 'خطا در ارتباط با سرور'; }
}

document.addEventListener('DOMContentLoaded', () => {
    createStars(); createBgHearts();
    const input = document.getElementById('password-input');
    document.getElementById('unlock-btn').addEventListener('click', checkPassword);
    input.addEventListener('keypress', e => { if (e.key === 'Enter') checkPassword(); });
    input.focus();
});
"""

js_love = r"""function createStars() {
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
    const e = ['\u{1F496}', '\u{1F495}', '\u{1F497}', '\u{1F319}', '\u2728', '\u{1F498}', '\u{1F90D}'];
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

function startHeartRain() {
    const c = document.getElementById('floating-hearts');
    const e = ['\u{1F496}', '\u{1F495}', '\u{1F497}', '\u{1F498}', '\u2728', '\u{1F319}', '\u{1F49D}', '\u{1F90D}', '\u{1F4AB}'];
    for (let i = 0; i < 40; i++) setTimeout(() => spawnHeart(c, e, Math.random() * 100), i * 60);
    setInterval(() => spawnHeart(c, e, Math.random() * 100), 500);
    document.addEventListener('click', ev => {
        const x = (ev.clientX / window.innerWidth) * 100;
        spawnHeart(c, e, x);
    });
}

function spawnHeart(c, e, left) {
    const h = document.createElement('div');
    h.className = 'pop-heart';
    h.textContent = e[Math.floor(Math.random() * e.length)];
    h.style.left = left + '%';
    h.style.fontSize = (Math.random() * 24 + 18) + 'px';
    h.style.animationDuration = (Math.random() * 2.5 + 3) + 's';
    c.appendChild(h);
    setTimeout(() => h.remove(), 5500);
}

document.addEventListener('DOMContentLoaded', () => { createStars(); createBgHearts(); startHeartRain(); });
"""

with open(os.path.join(BASE, "static", "script.js"), "w", encoding="utf-8") as f:
    f.write(js_script)
    
with open(os.path.join(BASE, "static", "love.js"), "w", encoding="utf-8") as f:
    f.write(js_love)

print("FIXED! JS files overwritten successfully.")