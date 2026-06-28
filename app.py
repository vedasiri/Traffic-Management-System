from flask import Flask, render_template, redirect, request, url_for
import csv
import os
import smtplib
import time
from email.message import EmailMessage

app = Flask(__name__)

# =========================
# EMAIL CONFIG
# =========================
EMAIL_ENABLED = True
EMAIL_COOLDOWN = 60

SENDER_EMAIL = "your_email@gmail.com"
SENDER_APP_PASSWORD = "your_app_password"

RECEIVER_EMAILS = [
    "receiver1@gmail.com",
    "receiver2@gmail.com"
]

LAST_EMAIL_TIME = 0

# =========================
# PATH CONFIG
# =========================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")

JUNCTIONS_FILE = os.path.join(DATA_DIR, "traffic_data.csv")
CITY_JUNCTIONS_FILE = os.path.join(DATA_DIR, "city_junctions.csv")

# =========================
# CSV READER
# =========================
def read_csv(file_path):
    data = []

    if not os.path.exists(file_path):
        return data

    with open(file_path, newline="", encoding="utf-8") as csvfile:
        reader = csv.DictReader(csvfile)

        for row in reader:
            data.append(row)

    return data


def get_cities():
    data = read_csv(CITY_JUNCTIONS_FILE)
    cities = sorted(set(row["city"] for row in data))
    return cities


def get_junctions_by_city(city):
    data = read_csv(CITY_JUNCTIONS_FILE)

    junctions = []
    for row in data:
        if row["city"] == city:
            junctions.append(row)

    return junctions


# =========================
# HOME PAGE
# =========================
@app.route("/")
def index():
    return render_template("index.html")


# =========================
# LOGIN PAGE
# =========================
@app.route("/login", methods=["GET"])
def login_page():
    return render_template("login.html")


# =========================
# LOGIN HANDLER
# =========================
@app.route("/login", methods=["POST"])
def login_handler():
    role = request.form.get("role")

    if role in ["admin", "user"]:
        return redirect(url_for("select_city", role=role))

    return redirect("/login")


# =========================
# SELECT CITY
# =========================
@app.route("/select-city/<role>")
def select_city(role):
    cities = get_cities()

    return render_template(
        "select_city.html",
        role=role,
        cities=cities
    )


# =========================
# SELECT JUNCTION
# =========================
@app.route("/select-junction/<role>", methods=["POST"])
def select_junction(role):
    city = request.form.get("city")
    junctions = get_junctions_by_city(city)

    map_center_lat = junctions[0]["latitude"] if junctions else 16.5062
    map_center_lng = junctions[0]["longitude"] if junctions else 80.6480

    return render_template(
        "select_junction.html",
        role=role,
        city=city,
        junctions=junctions,
        map_center_lat=map_center_lat,
        map_center_lng=map_center_lng
    )


# =========================
# OPEN DASHBOARD
# =========================
@app.route("/open-dashboard/<role>", methods=["POST"])
def open_dashboard(role):
    city = request.form.get("city")
    junction = request.form.get("junction")

    if role == "admin":
        return redirect(url_for("admin_dashboard", city=city, junction=junction))
    else:
        return redirect(url_for("user_dashboard", city=city, junction=junction))


# =========================
# USER DASHBOARD
# =========================
@app.route("/user-dashboard")
def user_dashboard():
    city = request.args.get("city")
    selected_junction = request.args.get("junction")

    data = read_csv(JUNCTIONS_FILE)

    junctions = []
    for d in data:
        junctions.append({
            "name": d.get("junction", ""),
            "vehicles": int(d.get("vehicles", 0)),
            "wait": int(d.get("wait_time", 0))
        })

    return render_template(
        "user/user_dashboard.html",
        junctions=junctions,
        city=city,
        selected_junction=selected_junction
    )


# =========================
# ADMIN DASHBOARD
# =========================
@app.route("/admin-dashboard")
def admin_dashboard():
    city = request.args.get("city")
    selected_junction = request.args.get("junction")

    data = read_csv(JUNCTIONS_FILE)

    junction_names = []
    traffic_values = []
    wait_times = []

    for d in data:
        junction_names.append(d.get("junction", ""))
        traffic_values.append(int(d.get("vehicles", 0)))
        wait_times.append(int(d.get("wait_time", 0)))

    alert_message = f"Heavy traffic detected at {selected_junction}"
    send_email_alert(alert_message)

    alerts = [
        {"type": "Traffic", "message": alert_message, "time": "Just now"}
    ]

    avg_wait = sum(wait_times) // len(wait_times) if wait_times else 0

    return render_template(
        "admin/admin_dashboard.html",
        total_junctions=len(junction_names),
        avg_wait_time=avg_wait,
        system_efficiency=85,
        junction_names=junction_names,
        traffic_values=traffic_values,
        wait_times=wait_times,
        alerts=alerts,
        city=city,
        selected_junction=selected_junction
    )


# =========================
# EMAIL ALERT FUNCTION
# =========================
def send_email_alert(message):
    global LAST_EMAIL_TIME

    if not EMAIL_ENABLED:
        return

    now = time.time()

    if now - LAST_EMAIL_TIME < EMAIL_COOLDOWN:
        return

    try:
        msg = EmailMessage()
        msg["From"] = SENDER_EMAIL
        msg["To"] = ", ".join(RECEIVER_EMAILS)
        msg["Subject"] = "🚦 Smart Traffic Alert"

        msg.set_content(
            f"""
Smart Traffic Alert

{message}

Time: {time.strftime('%H:%M:%S')}
"""
        )

        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(SENDER_EMAIL, SENDER_APP_PASSWORD)
            server.send_message(msg)

        LAST_EMAIL_TIME = now
        print("✅ Email alert sent")

    except Exception as e:
        print("❌ Email error:", e)


# =========================
# RUN SERVER
# =========================
if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)