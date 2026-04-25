from flask import Flask, request, render_template_string, send_from_directory
from ultralytics import YOLO
from werkzeug.utils import secure_filename
import os
import cv2
import time

app = Flask(__name__)
app.secret_key = "secret123"

# ================= MODEL =================
model = YOLO("runs/detect/train-2/weights/best.pt")

UPLOAD_FOLDER = "uploads"
RESULT_FOLDER = "results"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(RESULT_FOLDER, exist_ok=True)

# ================= NAVBAR =================
NAVBAR = """
<div class="navbar">
    <div class="logo">🚦 TrafficAI</div>
    <div class="nav">
        <a href="/">Home</a>
        <a href="/features">Features</a>
        <a href="/detect">Detection</a>
        <a href="/rules">Rules</a>
        <a href="/about">About Us</a>
    </div>
</div>
"""

# ================= BASE CSS =================
BASE_CSS = """
<style>
body {
    margin: 0;
    font-family: 'Segoe UI', sans-serif;
    background: #050816;
    color: white;
}
body::before {
    content: "";
    position: fixed;
    width: 400px;
    height: 400px;
    background: #00e5ff;
    filter: blur(200px);
    opacity: 0.08;
    top: -100px;
    left: -100px;
    z-index: -1;
}
.navbar {
    display: flex;
    justify-content: space-between;
    padding: 18px 50px;
    background: rgba(0,0,0,0.3);
    backdrop-filter: blur(10px);
    position: sticky;
    top: 0;
}
.logo {
    color: #00e5ff;
    font-weight: bold;
    font-size: 20px;
}
.nav a {
    margin-left: 25px;
    color: #ddd;
    text-decoration: none;
}
.nav a:hover {
    color: #00e5ff;
}
h1,p {
    text-align: center;
}
</style>
"""

# ================= FILE SERVE =================
@app.route("/uploads/<filename>")
def uploaded_file(filename):
    return send_from_directory(UPLOAD_FOLDER, filename)

@app.route("/results/<filename>")
def result_file(filename):
    return send_from_directory(RESULT_FOLDER, filename)

# ================= HOME =================
@app.route("/")
def home():
    return render_template_string(BASE_CSS + NAVBAR + """
<!DOCTYPE html>
<html>
<head>
<title>TrafficAI</title>

<style>

/* HERO */
.hero {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 80px 10%;
    gap: 50px;
}

/* TEXT */
.hero-text h1 {
    font-size: 52px;
    margin: 0;
    line-height: 1.2;
}

.hero-text span {
    color: #00e5ff;
}

.hero-text p {
    color: #b8c1ec;
    max-width: 420px;
    margin-top: 15px;
    font-size: 16px;
}

/* BUTTONS */
.btn {
    padding: 12px 22px;
    border-radius: 30px;
    border: none;
    margin-top: 25px;
    cursor: pointer;
    font-weight: bold;
    transition: 0.3s;
}

.primary {
    background: linear-gradient(90deg, #00e5ff, #0077ff);
    color: black;
}

.primary:hover {
    transform: scale(1.05);
}

.secondary {
    background: transparent;
    border: 1px solid #00e5ff;
    color: #00e5ff;
    margin-left: 10px;
}

.secondary:hover {
    background: #00e5ff;
    color: black;
}

/* STATS */
.stats {
    display: flex;
    gap: 35px;
    margin-top: 35px;
}

.stats div {
    background: rgba(255,255,255,0.06);
    padding: 15px 20px;
    border-radius: 12px;
    text-align: center;
    backdrop-filter: blur(10px);
}

/* IMAGE */
.hero img {
    width: 420px;
    border-radius: 20px;
    box-shadow: 0 0 30px rgba(0,229,255,0.2);
    transition: 0.4s;
}

.hero img:hover {
    transform: scale(1.03);
}

/* RESPONSIVE */
@media (max-width: 900px) {
    .hero {
        flex-direction: column;
        text-align: center;
    }

    .hero img {
        width: 100%;
        max-width: 350px;
    }

    .stats {
        justify-content: center;
        flex-wrap: wrap;
    }
}
</style>

</head>

<body>

<div class="hero">

    <div class="hero-text">
        <h1>Smart Traffic <br><span>Monitoring System</span></h1>

        <p>
            Real-time detection of helmet and mobile phone violations using YOLO AI.
            Faster, smarter, and automated surveillance system for modern roads.
        </p>

        <button class="btn primary" onclick="location.href='/detect'">
            Start Detection
        </button>
        <button class="btn secondary">
            Learn More
        </button>

        <div class="stats">
            <div><b>99.2%</b><br>Accuracy</div>
            <div><b>&lt;2s</b><br>Detection</div>
            <div><b>24/7</b><br>Monitoring</div>
        </div>
    </div>

    <img src="https://images.unsplash.com/photo-1502877338535-766e1452684a?auto=format&fit=crop&w=800&q=60">

</div>

</body>
</html>
""")

# ================= FEATURES =================
@app.route("/features")
def features():
    return render_template_string(BASE_CSS + NAVBAR + """
<html>
<head>

<style>
.container {
    text-align: center;
    padding: 40px;
}

.grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 25px;
    margin-top: 30px;
}

.card {
    background: rgba(255,255,255,0.05);
    padding: 20px;
    border-radius: 10px;
}

h1 span { color: #00c3ff; }
</style>
</head>
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.0/css/all.min.css">
<body>

<div class="container">
    <h1>Advanced <span>Features</span></h1>
    <p>YOLO-powered detection system</p>

<div class="grid">

    <div class="card">
        <i class="fa-solid fa-helmet-safety fa-2x" style="color:#00e5ff;"></i>
        <h3>Helmet Detection</h3>
        <p>Automatically identifies riders without helmets using advanced computer vision and AI algorithms for instant violation detection.</p>
    </div>

    <div class="card">
        <i class="fa-solid fa-mobile-screen-button fa-2x" style="color:#00e5ff;"></i>
        <h3>Mobile Detection</h3>
        <p>Detects drivers using mobile phones while driving, one of the leading causes of road accidents worldwide.</p>
    </div>

    <div class="card">
        <i class="fa-solid fa-bell fa-2x" style="color:#00e5ff;"></i>
        <h3>Instant Alerts</h3>
        <p>Real-time notifications when unsafe driving behavior is detected, enabling immediate response and enforcement.</p>
    </div>

    <div class="card">
        <i class="fa-solid fa-brain fa-2x" style="color:#00e5ff;"></i>
        <h3>AI Processing</h3>
        <p>Powered by YOLO (You Only Look Once) neural network, achieving industry-leading accuracy and speed in object detection.</p>
    </div>

    <div class="card">
        <i class="fa-solid fa-video fa-2x" style="color:#00e5ff;"></i>
        <h3>Multi Input</h3>
        <p>Process images from various sources including CCTV cameras, dashcams, and uploaded photos for comprehensive monitoring.</p>
    </div>

    <div class="card">
        <i class="fa-solid fa-chart-line fa-2x" style="color:#00e5ff;"></i>
        <h3>Analytics</h3>
        <p>Track violation trends, generate reports, and gain insights into traffic safety patterns over time.</p>
    </div>

</div>
</div>

</body>
</html>
""")

# ================= DETECT PAGE =================
@app.route("/detect")
def detect():
    return render_template_string(BASE_CSS + NAVBAR + """
<style>
.upload-box{
    text-align:center;
    margin-top:80px;
}

.upload-box h2{
    font-size:28px;
    color:#00e5ff;
    margin-bottom:20px;
}

.upload-box form{
    display:flex;
    flex-direction:column;
    align-items:center;
    gap:15px;
}

.upload-box input{
    color:white;
}

.upload-box button{
    padding:10px 25px;
    border:none;
    border-radius:25px;
    background:linear-gradient(90deg,#00e5ff,#0077ff);
    cursor:pointer;
    font-weight:bold;
}
</style>

<div class="upload-box">
    <h2>Upload Image</h2>

    <form action="/detection" method="POST" enctype="multipart/form-data">
        <input type="file" name="file" required>
        <button type="submit">Detect</button>
    </form>
</div>
""")

# ================= RULES =================
@app.route("/rules")
def rules():
    return render_template_string(BASE_CSS + NAVBAR + """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Traffic Rules</title>

<style>


/* Title */
.title {
    text-align: center;
    margin-top: 40px;
}

.title h1 {
    font-size: 32px;
}

.title span {
    color: #00c3ff;
}

.title p {
    font-size: 14px;
    color: #ccc;
}

/* Cards */
.container {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 25px;
    padding: 40px;
    max-width: 900px;
    margin: auto;
}

.card {
    background: rgba(255,255,255,0.05);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 12px;
    padding: 20px;
    color: white;
}

.card h3 {
    margin: 10px 0;
}

.card p {
    font-size: 13px;
    color: #ccc;
}

/* Bottom Section */
.bottom-box {
    max-width: 900px;
    margin: 20px auto;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid rgba(0,195,255,0.3);
    background: rgba(0,195,255,0.05);
}

.bottom-box h3 {
    text-align: center;
    margin-bottom: 15px;
}

.guidelines {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    font-size: 13px;
    gap: 10px;
}

.guidelines div {
    color: #00ffa6;
}
</style>

</head>
<body>

<div class="title">
    <h1>Traffic <span>Safety Rules</span></h1>
    <p>Follow these essential rules to ensure your safety and others on the road</p>
</div>

<div class="container">
    <div class="card">
        <h3>Always Wear a Helmet</h3>
        <p>Helmets reduce the risk of head injury by 69% and death by 42% in motorcycle accidents.</p>
    </div>

    <div class="card">
        <h3>No Mobile Phone Usage</h3>
        <p>Using a phone while driving increases accident risk significantly.</p>
    </div>

    <div class="card">
        <h3>Follow Traffic Signals</h3>
        <p>Obey all traffic lights, signs, and road markings.</p>
    </div>

    <div class="card">
        <h3>Maintain Safe Distance</h3>
        <p>Keep a safe distance from vehicles ahead to avoid collisions.</p>
    </div>
</div>

<div class="bottom-box">
    <h3>Additional Safety Guidelines</h3>
    <div class="guidelines">
        <div>✔ Use indicators properly</div>
        <div>✔ Check blind spots</div>
        <div>✔ Respect speed limits</div>
        <div>✔ Stay alert and focused</div>
        <div>✔ Regular vehicle maintenance</div>
        <div>✔ Never drive under influence</div>
    </div>
</div>

</body>
</html>

""")

# ================= ABOUT =================
@app.route("/about")
def about():
    return render_template_string(BASE_CSS + NAVBAR + """
<!DOCTYPE html>
<html>
<head>
<title>About Us - TrafficAI</title>

<style>

/* HERO */
.container {
    max-width: 1000px;
    margin: auto;
    padding: 60px 20px;
    text-align: center;
}

h1 {
    font-size: 45px;
}

h1 span {
    color: #00e5ff;
}

p {
    color: #b8c1ec;
    font-size: 16px;
    line-height: 1.6;
}

/* CARDS */
.cards {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
    gap: 20px;
    margin-top: 40px;
}

.card {
    background: rgba(255,255,255,0.06);
    padding: 25px;
    border-radius: 15px;
    backdrop-filter: blur(10px);
    transition: 0.3s;
}

.card:hover {
    transform: translateY(-5px);
    background: rgba(0,229,255,0.08);
}

.card h3 {
    color: #00e5ff;
}

/* TEAM SECTION */
.team {
    margin-top: 60px;
}

.team h2 {
    color: #00e5ff;
    margin-bottom: 20px;
}

.team-grid {
    display: flex;
    justify-content: center;
    gap: 20px;
    flex-wrap: wrap;
}

.member {
    background: rgba(255,255,255,0.05);
    padding: 20px;
    border-radius: 15px;
    width: 200px;
}
</style>

</head>

<body>

<!-- CONTENT -->
<div class="container">

    <h1>About <span>TrafficAI</span></h1>

    <p>
        TrafficAI is an intelligent traffic monitoring system powered by YOLO-based deep learning.
        It is designed to detect helmet violations and mobile phone usage in real-time to improve road safety.
    </p>

    <div class="cards">
        <div class="card">
            <h3>🚀 Our Mission</h3>
            <p>To reduce road accidents using AI-powered surveillance systems.</p>
        </div>

        <div class="card">
            <h3>🤖 Technology</h3>
            <p>YOLO object detection + Flask web framework + real-time processing.</p>
        </div>

        <div class="card">
            <h3>🌍 Impact</h3>
            <p>Helping smart cities build safer and automated traffic systems.</p>
        </div>
    </div>

    <div class="team">
        <h2>Our System Goals</h2>

        <div class="team-grid">
            <div class="member">
                <h3>Helmet Detection</h3>
                <p>Detects riders without helmets instantly</p>
            </div>

            <div class="member">
                <h3>Phone Usage</h3>
                <p>Identifies distracted driving behavior</p>
            </div>

            <div class="member">
                <h3>Real-Time AI</h3>
                <p>Fast detection with YOLO model</p>
            </div>
        </div>
    </div>

</div>

</body>
</html>

""")

# ================= DETECTION =================
@app.route("/detection", methods=["POST"])
def detection():

    file = request.files.get("file")

    result = ""
    alert = []
    image_path = ""
    output_image = ""

    if file:

        filename = secure_filename(file.filename)
        filepath = os.path.join(UPLOAD_FOLDER, filename)
        file.save(filepath)

        results = model.predict(filepath, conf=0.4)

        detected = []

        helmet_found = False
        no_helmet_found = False
        phone_found = False

        output_name = str(int(time.time())) + "_" + filename

        for r in results:

            annotated_img = r.plot()
            cv2.imwrite(os.path.join(RESULT_FOLDER, output_name), annotated_img)

            for box in r.boxes:
                conf = float(box.conf[0])
                cls = int(box.cls[0])
                name = model.names[cls]

                if conf > 0.5:
                    detected.append(name)

                    if name == "helmet":
                        helmet_found = True

                    if name == "no_helmet":
                        no_helmet_found = True

                    if name in ["phone", "mobile_phone"]:
                        phone_found = True

        # FINAL SMART LOGIC
        alert = []

        # PRIORITY RULES
        if phone_found:
            alert.append("🔴 Using phone while driving!")

        elif helmet_found and not no_helmet_found:
            alert.append("🟢 Safe driving: Helmet detected")

        elif no_helmet_found and not helmet_found:
            alert.append("⚠️ No helmet detected!")

        elif helmet_found and no_helmet_found:
            alert.append("⚠️ Conflicting detection: Uncertain helmet status")

        else:
            alert.append("🟡 Unable to confirm: Uncertain situation")

        result = ", ".join(detected)

        image_path = f"/uploads/{filename}"
        output_image = f"/results/{output_name}"

    return render_template_string(BASE_CSS + NAVBAR + """
<h2 style="text-align:center;">Result</h2>

<p>{{result}}</p>

{% for a in alert %}
<p style="color:red">{{a}}</p>
{% endfor %}

<div style="text-align:center;">
<img src="{{image_path}}" width="300">
<img src="{{output_image}}" width="300">
</div>
""",
result=result,
alert=alert,
image_path=image_path,
output_image=output_image
)

# ================= CHECK =================
@app.route("/check")
def check():
    return "SERVER WORKING"

# ================= RUN =================
if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)