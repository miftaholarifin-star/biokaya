# =============================================================
# BIOKAYA - Sistem Biodigester Cerdas Berbasis IoT Antares-LoRaWAN
# Pencipta  : Dinda Natasya
# Institusi : Telkom University Purwokerto
# Versi     : 1.0
# =============================================================

from flask import Flask, render_template, redirect, url_for, session, request, jsonify
from config import Config
from modules.auth import login_required, authenticate_user
from modules.sensor_service import get_latest_sensor_data, get_sensor_history
from modules.alert_engine import get_active_alerts, resolve_alert
from modules.production_service import get_production_summary, save_production_log
from modules.report_service import generate_report
from modules.antares_client import AntaresClient

app = Flask(__name__)
app.config.from_object(Config)

antares = AntaresClient(
    base_url=app.config["ANTARES_BASE_URL"],
    access_key=app.config["ANTARES_ACCESS_KEY"]
)

# ── AUTH ──────────────────────────────────────────────────────

@app.route("/", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        user = authenticate_user(username, password)
        if user:
            session["user"] = user
            return redirect(url_for("dashboard"))
        error = "Username atau password salah."
    return render_template("login.html", error=error)

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))

# ── DASHBOARD ─────────────────────────────────────────────────

@app.route("/dashboard")
@login_required
def dashboard():
    sensor_data = get_latest_sensor_data()
    alerts      = get_active_alerts(limit=5)
    production  = get_production_summary()
    return render_template("dashboard.html",
                           sensor_data=sensor_data,
                           alerts=alerts,
                           production=production)

# ── SENSOR MONITORING ─────────────────────────────────────────

@app.route("/monitoring")
@login_required
def monitoring():
    history = get_sensor_history(limit=50)
    return render_template("sensor_monitoring.html", history=history)

@app.route("/api/sensor/latest")
@login_required
def api_sensor_latest():
    data = get_latest_sensor_data()
    return jsonify(data)

@app.route("/api/sensor/pull")
@login_required
def api_sensor_pull():
    """Tarik data terbaru dari Antares."""
    result = antares.get_latest_sensor_data(
        app_name=app.config["ANTARES_APP_NAME"],
        device_name=app.config["ANTARES_DEVICE_NAME"]
    )
    return jsonify(result)

# ── PRODUKSI ──────────────────────────────────────────────────

@app.route("/production", methods=["GET", "POST"])
@login_required
def production():
    message = None
    if request.method == "POST":
        log = {
            "tanggal"         : request.form.get("tanggal"),
            "input_kotoran"   : float(request.form.get("input_kotoran", 0)),
            "produksi_gas"    : float(request.form.get("produksi_gas", 0)),
            "digestate"       : float(request.form.get("digestate", 0)),
            "pupuk_organik"   : float(request.form.get("pupuk_organik", 0)),
        }
        save_production_log(log)
        message = "Data produksi berhasil disimpan."
    summary = get_production_summary()
    return render_template("production.html", summary=summary, message=message)

# ── ALERT ─────────────────────────────────────────────────────

@app.route("/alerts")
@login_required
def alerts():
    active = get_active_alerts()
    return render_template("alerts.html", alerts=active)

@app.route("/alerts/resolve/<int:alert_id>", methods=["POST"])
@login_required
def resolve(alert_id):
    tindakan = request.form.get("tindakan", "")
    resolve_alert(alert_id, tindakan, pelaksana=session["user"]["nama"])
    return redirect(url_for("alerts"))

# ── LAPORAN ───────────────────────────────────────────────────

@app.route("/reports")
@login_required
def reports():
    periode = request.args.get("periode", "bulanan")
    report  = generate_report(periode)
    return render_template("reports.html", report=report, periode=periode)

# ── MAIN ──────────────────────────────────────────────────────

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
