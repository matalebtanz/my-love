import os

BASE = os.path.dirname(os.path.abspath(__file__))

files = {}

files["app.py"] = '''from flask import Flask, render_template, request, jsonify, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "love-site-secret-key-2025"

VALID_PASSWORDS = {
    "8/3/1405", "8-3-1405", "8.3.1405",
    "1405/3/8", "1405-3-8", "1405.3.8",
    "\\u06f8/\\u06f3/\\u06f1\\u06f4\\u06f0\\u06f5", "\\u06f8-\\u06f3-\\u06f1\\u06f4\\u06f0\\u06f5", "\\u06f8.\\u06f3.\\u06f1\\u06f4\\u06f0\\u06f5",
    "1405/03/08", "1405-03-08",
    "\\u06f8 \\u062e\\u0631\\u062f\\u0627\\u062f \\u06f1\\u06f4\\u06f0\\u06f5", "8 \\u062e\\u0631\\u062f\\u0627\\u062f 1405",
}

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/check-password", methods=["POST"])
def check_password():
    data = request.get_json()
    password = (data.get("password") or "").strip()
    normalized = " ".join(password.split())
    if normalized in VALID_PASSWORDS:
        session["unlocked"] = True
        return jsonify({"success": True, "redirect": url_for("love_page")})
    return jsonify({"success": False, "message": "\\u0631\\u0645\\u0632 \\u0627\\u0634\\u062a\\u0628\\u0627\\u0647\\u0647... \\u062f\\u0648\\u0628\\u0627\\u0631\\u0647 \\u0641\\u06a9\\u0631 \\u06a9\\u0646 \\U0001f4ad"})

@app.route("/love")
def love_page():
    if not session.get("unlocked"):
        return redirect(url_for("home"))
    return render_template("love.html")

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
'''

files["templates/index.html"] = '''<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>For My Little Moon</title>
    <link rel="stylesheet" href="{{ url_for('static', filename='style.css') }}">
    <link href="https://fonts.googleapis.com/css2?family=Lalezar&family=Vazirmatn:wght@400;700&display=swap" rel="stylesheet">
</head>
<body class="lock-body">
    <div id="stars"></div>
    <div id="hearts-bg"></div>
    <div class="lock-container">
        <div class="floating-heart">\\U0001f496</div>
        <h1 class="lock-title">\\u06cc\\u0647 \\u0631\\u0627\\u0632 \\u06a9\\u0648\\u0686\\u06cc\\u06a9...</h1>
        <p class="lock-subtitle">\\u0628\\u0631\\u0627\\u06cc \\u062f\\u06cc\\u062f\\u0646\\u0634 \\u0628\\u0627\\u06cc\\u062f \\u0631\\u0645\\u0632 \\u0631\\u0648 \\u0628\\u062f\\u0648\\u0646\\u06cc \\U0001f319</p>
        <div class="input-wrapper">
            <input type="text" id="password-input" placeholder="\\u0631\\u0645\\u0632 \\u0631\\u0648 \\u0648\\u0627\\u0631\\u062f \\u06a9\\u0646..." autocomplete="off">
            <button id="unlock-btn">\\u0628\\u0627\\u0632 \\u06a9\\u0646 \\u2728</button>
        </div>
        <p id="error-msg" class="error-msg"></p>
        <div class="hint">\\U0001f4a1 \\u06cc\\u0647 \\u062a\\u0627\\u0631\\u06cc\\u062e \\u062e\\u0627\\u0635</div>
    </div>
    <script src="{{ url_for('static', filename='script.js') }}"></script>
</body>
</html>
'''

files["templates/love.html"] = '''<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Love U To The Moon</title>
    <link rel="stylesheet" href="{{ url_for('static', filename='love.css') }}">
    <link href="https://fonts.googleapis.com/css2?family=Dancing+Script:wght@700&family=Lalezar&family=Vazirmatn:wght@400;700&display=swap" rel="stylesheet">
</head>
<body class="love-body">
    <div id="stars"></div>
    <div id="hearts-bg"></div>
    <div class="moon"></div>
    <div class="big-heart-wrap">
        <svg class="big-heart" viewBox="0 0 100 90" preserveAspectRatio="xMidYMid meet">
            <defs>
                <linearGradient id="heartGradient" x1="0%" y1="0%" x2="100%" y2="100%">
                    <stop offset="0%" stop-color="#ff6b9d"/>
                    <stop offset="50%" stop-color="#c44569"/>
                    <stop offset="100%" stop-color="#ff4757"/>
                </linearGradient>
                <filter id="glow">
                    <feGaussianBlur stdDeviation="2.5" result="blur"/>
                    <feMerge>
                        <feMergeNode in="blur"/>
                        <feMergeNode in="SourceGraphic"/>
                    </feMerge>
                </filter>
            </defs>
            <path d="M50,85 C50,85 5,55 5,30 C5,10 25,5 40,15 C45,18 48,22 50,26 C52,22 55,18 60,15 C75,5 95,10 95,30 C95,55 50,85 50,85 Z" fill="url(#heartGradient)" filter="url(#glow)"/>
        </svg>
        <div class="heart-text">
            <p class="love-line">love u to the moon</p>
            <p class="love-line">and back</p>
            <p class="love-line signature">my little moon \\U0001f319</p>
        </div>
    </div>
    <div id="floating-hearts"></div>
    <script src="{{ url_for('static', filename='love.js') }}"></script>
</body>
</html>
'''

files["static/style.css"] = '''* { margin: 0; padding: 0; box-sizing: border-box; }
html, body.lock-body {
    width: 100%; height: 100%; overflow: hidden;
    font-family: 'Vazirmatn', sans-serif;
    background: radial-gradient(ellipse at bottom, #1b2735 0%, #090a0f 100%);
    color: white;
}
#stars, #hearts-bg { position: fixed; inset: 0; width: 100%; height: 100%; pointer-events: none; }
#stars { z-index: 1; }
#hearts-bg { z-index: 2; }
.star { position: absolute; background: white; border-radius: 50%; animation: twinkle var(--dur, 3s) ease-in-out infinite; animation-delay: var(--delay, 0s); }
@keyframes twinkle { 0%,100% { opacity:.15; transform:scale(.7); } 50% { opacity:1; transform:scale(1.4); } }
.bg-heart { position: absolute; bottom: -40px; opacity: .25; animation: floatUp linear infinite; }
@keyframes floatUp { 0% { transform:translateY(0) rotate(0); opacity:0; } 10% { opacity:.35; } 90% { opacity:.35; } 100% { transform:translateY(-110vh) rotate(360deg); opacity:0; } }
.lock-container {
    position: relative; z-index: 10; margin: auto; top: 50%; transform: translateY(-50%);
    background: rgba(255,255,255,.06); backdrop-filter: blur(20px); -webkit-backdrop-filter: blur(20px);
    border: 1px solid rgba(255,255,255,.12); border-radius: 32px; padding: 50px 40px;
    max-width: 460px; width: 90%; text-align: center; box-shadow: 0 25px 70px rgba(255,107,157,.15);
}
.floating-heart { font-size: 64px; display: inline-block; animation: heartbeat 1.4s ease-in-out infinite; }
@keyframes heartbeat { 0%,100% { transform:scale(1); } 15% { transform:scale(1.2); } 30% { transform:scale(1); } 45% { transform:scale(1.12); } }
.lock-title { font-family: 'Lalezar', sans-serif; font-size: 2.6rem; margin: 18px 0 8px; background: linear-gradient(135deg,#ff6b9d,#ff4757,#c44569); -webkit-background-clip: text; background-clip: text; -webkit-text-fill-color: transparent; }
.lock-subtitle { color: rgba(255,255,255,.6); margin-bottom: 32px; font-size: .95rem; }
.input-wrapper { display: flex; gap: 10px; margin-bottom: 16px; }
#password-input { flex: 1; padding: 16px 20px; border-radius: 16px; border: 2px solid rgba(255,107,157,.25); background: rgba(255,255,255,.07); color: white; font-family: 'Vazirmatn', sans-serif; font-size: 1rem; outline: none; text-align: center; transition: .3s; }
#password-input::placeholder { color: rgba(255,255,255,.35); }
#password-input:focus { border-color: #ff6b9d; background: rgba(255,255,255,.1); box-shadow: 0 0 25px rgba(255,107,157,.3); }
#unlock-btn { padding: 16px 26px; border-radius: 16px; border: none; background: linear-gradient(135deg,#ff6b9d,#c44569); color: white; font-family: 'Vazirmatn', sans-serif; font-weight: 700; font-size: 1rem; cursor: pointer; transition: .3s; white-space: nowrap; }
#unlock-btn:hover { transform: translateY(-2px); box-shadow: 0 12px 35px rgba(255,107,157,.45); }
.error-msg { color: #ff4757; min-height: 24px; font-size: .9rem; }
.hint { margin-top: 20px; color: rgba(255,255,255,.3); font-size: .82rem; padding-top: 18px; border-top: 1px solid rgba(255,255,255,.08); }
@media (max-width: 600px) { .input-wrapper { flex-direction: column; } .lock-container { padding: 38px 26px; } .lock-title { font-size: 2rem; } }
'''

files["static/script.js"] = '''function createStars() {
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
    const e = ['\\U0001f496','\\U0001f495','\\U0001f497','\\U0001f319','\\u2728','\\U0001f498','\\U0001f90d'];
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
    if (!pwd) { err.textContent = '\\u0631\\u0645\\u0632 \\u0631\\u0648 \\u0648\\u0627\\u0631\\u062f \\u06a9\\u0646'; return; }
    err.textContent = '';
    try {
        const res = await fetch('/check-password', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ password: pwd }) });
        const data = await res.json();
        if (data.success) { window.location.href = data.redirect; }
        else { err.textContent = data.message || '\\u0631\\u0645\\u0632 \\u0627\\u0634\\u062a\\u0628\\u0627\\u0647\\u0647'; input.value = ''; input.focus(); }
    } catch (e) { err.textContent = '\\u062e\\u0637\\u0627 \\u062f\\u0631 \\u0627\\u0631\\u062a\\u0628\\u0627\\u0637 \\u0628\\u0627 \\u0633\\u0631\\u0648\\u0631'; }
}
document.addEventListener('DOMContentLoaded', () => {
    createStars(); createBgHearts();
    const input = document.getElementById('password-input');
    document.getElementById('unlock-btn').addEventListener('click', checkPassword);
    input.addEventListener('keypress', e => { if (e.key === 'Enter') checkPassword(); });
    input.focus();
});
'''

files["static/love.css"] = '''* { margin: 0; padding: 0; box-sizing: border-box; }
html, body.love-body {
    width: 100%; height: 100%; overflow: hidden;
    font-family: 'Vazirmatn', sans-serif;
    background: radial-gradient(ellipse at bottom, #1b2735 0%, #090a0f 100%);
    color: white;
}
#stars, #hearts-bg { position: fixed; inset: 0; width: 100%; height: 100%; pointer-events: none; }
#stars { z-index: 1; }
#hearts-bg { z-index: 2; }
.star { position: absolute; background: white; border-radius: 50%; animation: twinkle var(--dur, 3s) ease-in-out infinite; animation-delay: var(--delay, 0s); }
@keyframes twinkle { 0%,100% { opacity:.15; transform:scale(.7); } 50% { opacity:1; transform:scale(1.4); } }
.bg-heart { position: absolute; bottom: -40px; opacity: .25; animation: floatUp linear infinite; }
@keyframes floatUp { 0% { transform:translateY(0) rotate(0); opacity:0; } 10% { opacity:.35; } 90% { opacity:.35; } 100% { transform:translateY(-110vh) rotate(360deg); opacity:0; } }
.moon { position: absolute; top: 50px; right: 60px; width: 85px; height: 85px; border-radius: 50%; background: radial-gradient(circle at 32% 32%, #fff9c4, #ffeb3b); box-shadow: 0 0 50px rgba(255,235,59,.55), 0 0 100px rgba(255,235,59,.25); animation: moonGlow 5s ease-in-out infinite; z-index: 12; }
@keyframes moonGlow { 0%,100% { box-shadow: 0 0 50px rgba(255,235,59,.55), 0 0 100px rgba(255,235,59,.25); } 50% { box-shadow: 0 0 70px rgba(255,235,59,.85), 0 0 140px rgba(255,235,59,.4); } }
.big-heart-wrap { position: absolute; top: 50%; left: 50%; transform: translate(-50%, -50%); width: min(80vw, 480px); height: min(80vw, 480px); z-index: 15; display: flex; align-items: center; justify-content: center; animation: heartEnter 1.2s cubic-bezier(.34,1.56,.64,1); }
@keyframes heartEnter { 0% { transform:translate(-50%,-50%) scale(0) rotate(-10deg); opacity:0; } 70% { transform:translate(-50%,-50%) scale(1.06) rotate(2deg); } 100% { transform:translate(-50%,-50%) scale(1) rotate(0); opacity:1; } }
.big-heart { width: 100%; height: 100%; display: block; filter: drop-shadow(0 0 40px rgba(255,107,157,.7)); animation: heartbeatBig 1.6s ease-in-out infinite; }
@keyframes heartbeatBig { 0%,100% { transform:scale(1); } 14% { transform:scale(1.04); } 28% { transform:scale(1); } 42% { transform:scale(1.02); } 56% { transform:scale(1); } }
.heart-text { position: absolute; top: 50%; left: 50%; transform: translate(-50%,-50%); width: 70%; text-align: center; direction: ltr; pointer-events: none; }
.love-line { font-family: 'Dancing Script', cursive; font-size: clamp(1.2rem, 3.8vw, 2rem); color: white; line-height: 1.3; text-shadow: 0 0 12px rgba(255,255,255,.9), 0 0 25px rgba(255,107,157,.8); opacity: 0; animation: fadeUp 1s forwards; }
.love-line:nth-child(1) { animation-delay: 1.2s; }
.love-line:nth-child(2) { animation-delay: 1.9s; }
.love-line:nth-child(3) { animation-delay: 2.6s; font-size: clamp(.95rem, 2.8vw, 1.4rem); color: #ffd700; }
@keyframes fadeUp { from { opacity:0; transform:translateY(15px); } to { opacity:1; transform:translateY(0); } }
#floating-hearts { position: fixed; inset: 0; pointer-events: none; z-index: 18; }
.pop-heart { position: absolute; bottom: 0; animation: popUp 4.5s ease-out forwards; }
@keyframes popUp { 0% { transform:translateY(0) scale(0); opacity:0; } 15% { opacity:1; transform:translateY(-15vh) scale(1.2); } 100% { transform:translateY(-110vh) scale(.4) rotate(200deg); opacity:0; } }
@media (max-width: 600px) { .moon { width: 55px; height: 55px; top: 25px; right: 25px; } }
'''

files["static/love.js"] = '''function createStars() {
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
    const e = ['\\U0001f496','\\U0001f495','\\U0001f497','\\U0001f319','\\u2728','\\U0001f498','\\U0001f90d'];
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
    const e = ['\\U0001f496','\\U0001f495','\\U0001f497','\\U0001f498','\\u2728','\\U0001f319','\\U0001f49d','\\U0001f90d','\\U0001f4ab'];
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
'''

files["requirements.txt"] = "flask\n"

for rel_path, content in files.items():
    full_path = os.path.join(BASE, rel_path)
    os.makedirs(os.path.dirname(full_path), exist_ok=True) if os.path.dirname(full_path) else None
    with open(full_path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"[OK] {rel_path}  ({len(content)} bytes)")

print("\nDone! All files created.")
