from flask import Flask, request, jsonify, render_template, Response, url_for, redirect, session, flash
import cv2
import numpy as np
from utils.detection import detect_fire_smoke
from utils import db
import datetime
import threading

app = Flask(__name__)
app.secret_key = "fire-detection-secret-key-change-in-production"  # used to sign session cookies

# Initialize the SQLite database (creates tables + default admin if needed)
db.init_db()

# Open webcam
camera = cv2.VideoCapture(0)

# ====== Fire detection logging state (with cooldown to avoid duplicate rows) ======
COOLDOWN_SECONDS = 30        # minimum gap between two logged detections
_last_logged_time = None     # timestamp of the last record written to the DB
_log_lock = threading.Lock() # protects the cooldown state across threads


def log_fire_detection(result):
    """
    Save a fire detection event to SQLite, but only once per "event" --
    i.e. skip repeated inserts for the same ongoing fire by enforcing a
    cooldown period between consecutive log entries.
    """
    global _last_logged_time

    if not result.get("fire_detected"):
        return

    now = datetime.datetime.now()

    with _log_lock:
        if _last_logged_time is None or (now - _last_logged_time).total_seconds() > COOLDOWN_SECONDS:
            db.add_detection(intensity=result["intensity"], status="Fire Detected")
            _last_logged_time = now


# ====== ROUTES ======

@app.route("/")
def home():
    return render_template("index.html")  # Homepage with background


@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html", is_admin=session.get("is_admin", False))


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/contact")
def contact():
    return render_template("contact.html")


# ------ Admin authentication ------

@app.route("/admin/login", methods=["GET", "POST"])
def admin_login():
    # If already logged in, go straight to history
    if session.get("is_admin"):
        return redirect(url_for("history"))

    error = None
    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")

        if db.verify_admin(username, password):
            session["is_admin"] = True
            session["admin_username"] = username
            return redirect(url_for("history"))
        else:
            error = "Invalid username or password. Please try again."

    return render_template("admin_login.html", error=error)


@app.route("/admin/logout")
def admin_logout():
    session.pop("is_admin", None)
    session.pop("admin_username", None)
    return redirect(url_for("dashboard"))


# ------ Detection history (admin-only) ------

@app.route("/history")
def history():
    # Block direct URL access -- require an authenticated admin session
    if not session.get("is_admin"):
        return redirect(url_for("admin_login"))

    logs = db.get_all_detections()
    return render_template("history.html", logs=logs, admin_username=session.get("admin_username"))


@app.route("/detect", methods=["POST"])
def detect():
    try:
        frame_file = request.files['frame']
        npimg = np.frombuffer(frame_file.read(), np.uint8)
        frame = cv2.imdecode(npimg, cv2.IMREAD_COLOR)

        result = detect_fire_smoke(frame)

        # Persist to SQLite (cooldown-protected to avoid duplicate spam)
        log_fire_detection(result)

        return jsonify(result)

    except Exception as e:
        return jsonify({"error": str(e)}), 400


# ====== Live video stream ======
def generate_frames():
    while True:
        success, frame = camera.read()
        if not success:
            break

        result = detect_fire_smoke(frame)  # draws bounding boxes + triggers alarm

        # Persist to SQLite (cooldown-protected to avoid duplicate spam)
        log_fire_detection(result)

        ret, buffer = cv2.imencode('.jpg', frame)
        frame = buffer.tobytes()

        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')


@app.route('/video_feed')
def video_feed():
    return Response(generate_frames(),
                    mimetype='multipart/x-mixed-replace; boundary=frame')


if __name__ == "__main__":
    print("🔥 Server is running! Open http://127.0.0.1:5000/ in your browser")
    app.run(host="0.0.0.0", port=5000, debug=True, use_reloader=False)
