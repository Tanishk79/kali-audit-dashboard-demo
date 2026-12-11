
from flask import Flask, render_template, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api/status")
def status():
    return jsonify({
        "project": "Kali Audit Dashboard",
        "day": 28,
        "status": "Running",
        "mode": "Public Demo"
    })

@app.route("/api/modules")
def modules():
    return jsonify({
        "modules": [
            "Evidence Management",
            "Hash Verification",
            "Audit Reports",
            "System Information",
            "Network Information",
            "Security Audit",
            "Process Monitoring",
            "Authentication Monitoring"
        ]
    })

@app.route("/api/system")
def system():
    return jsonify({
        "hostname": "demo-kali",
        "system": "Linux",
        "machine": "x86_64",
        "release": "Demo Environment"
    })

@app.route("/api/network")
def network():
    return jsonify({
        "interfaces": [
            {"name": "eth0", "status": "Demo"},
            {"name": "lo", "status": "Demo"}
        ],
        "note": "Sample data only"
    })

@app.route("/api/security")
def security():
    return jsonify({
        "firewall": "Demo",
        "ufw": "Enabled (sample)",
        "root_access": False,
        "note": "Sample security information"
    })

@app.route("/api/monitoring")
def monitoring():
    return jsonify({
        "cpu_usage_percent": 24.5,
        "memory_usage_percent": 48.2,
        "mode": "Sample Data"
    })

@app.route("/api/authentication")
def authentication():
    return jsonify({
        "failed_authentication_count": 0,
        "events": [],
        "note": "No real authentication logs are exposed"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001, debug=False)
