from flask import Flask, request, redirect, render_template_string
import json
import os

app = Flask(__name__)

DATA_FILE = "data.json"


# =========================
# DATEN
# =========================

def load_data():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


# =========================
# HTML (direkt eingebaut)
# =========================

FORM_HTML = """
<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Zahlen & Bedeutung</title>

<style>
body {
    margin:0;
    font-family: Arial;
    background: linear-gradient(135deg,#0f172a,#1e293b);
    color:white;
}
.container { max-width:500px; margin:auto; padding:20px; }
.card {
    background: rgba(255,255,255,0.06);
    padding:15px;
    border-radius:14px;
    margin-bottom:12px;
}
input, textarea {
    width:100%;
    padding:10px;
    border-radius:10px;
    border:none;
    margin-top:5px;
}
button {
    width:100%;
    padding:12px;
    border:none;
    border-radius:12px;
    background:#6366f1;
    color:white;
    font-size:16px;
}
</style>
</head>

<body>
<div class="container">

<h2>🔢 Zahlen & Bedeutung</h2>

<form method="POST">

<div class="card">
Name<br>
<input name="name">
</div>

<div class="card">
Lieblingszahl<br>
<input name="fav_number">
</div>

<div class="card">
Bedeutung<br>
<textarea name="reason"></textarea>
</div>

<div class="card">
π: <input name="pi"><br><br>
e: <input name="e"><br><br>
φ: <input name="phi">
</div>

<button>✨ Absenden</button>

</form>

</div>
</body>
</html>
"""


THANKS_HTML = """
<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Danke</title>
</head>
<body style="background:#0f172a;color:white;text-align:center;padding-top:80px;font-family:Arial;">
<h1>Danke ✨</h1>
<p>Deine Antwort wurde gespeichert.</p>
<a href="/" style="color:#6366f1;">Zurück</a>
</body>
</html>
"""


# =========================
# ROUTES
# =========================

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        data = load_data()

        data.append({
            "name": request.form.get("name"),
            "fav_number": request.form.get("fav_number"),
            "reason": request.form.get("reason"),
            "pi": request.form.get("pi"),
            "e": request.form.get("e"),
            "phi": request.form.get("phi"),
        })

        save_data(data)
        return redirect("/thanks")

    return render_template_string(FORM_HTML)


@app.route("/thanks")
def thanks():
    return render_template_string(THANKS_HTML)


@app.route("/results")
def results():
    data = load_data()
    return {"total": len(data), "entries": data}


# =========================
# START
# =========================

if __name__ == "__main__":
    app.run()