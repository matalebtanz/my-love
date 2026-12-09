import os
from flask import Flask, render_template, request, jsonify, redirect, url_for, session, send_from_directory

# مسیر دقیق و مطلق پوشه‌های templates و static
base_dir = os.path.abspath(os.path.dirname(__file__))

app = Flask(__name__, 
            template_folder=os.path.join(base_dir, 'templates'),
            static_folder=os.path.join(base_dir, 'static'))
            
app.secret_key = "love-site-secret-key-2025"

# تنظیمات مهم برای کارکرد صحیح Session روی HTTPS (محیط Render)
app.config['SESSION_COOKIE_SECURE'] = True
app.config['SESSION_COOKIE_SAMESITE'] = 'Lax'

VALID_PASSWORDS = {
    "8/3/1405", "8-3-1405", "8.3.1405",
    "1405/3/8", "1405-3-8", "1405.3.8",
    "۸/۳/۱۴۰۵", "۸-۳-۱۴۰۵", "۸.۳.۱۴۰۵",
    "1405/03/08", "1405-03-08",
    "۸ خرداد ۱۴۰۵", "8 خرداد 1405",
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
    return jsonify({"success": False, "message": "رمز اشتباهه... دوباره فکر کن 💭"})

@app.route("/love")
def love_page():
    if not session.get("unlocked"):
        return redirect(url_for("home"))
    return render_template("love.html")

@app.route("/music")
def serve_music():
    directory = os.path.join(base_dir, 'static')
    return send_from_directory(directory, 'music.mp3')

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(debug=False, host="0.0.0.0", port=port)
