
from flask import Flask, request, render_template_string
from datetime import datetime, timezone
from functools import wraps
import os

app = Flask(__name__)

VISITS = []
PASSWORD = os.environ.get("DASHBOARD_PASSWORD", "change-me")

@app.route("/")
def home():
    return """
    <h2>Press agree for Lisa's tits 🍒🍒</h2>
    <p>This experiment records your public IP address
    if you consent.</p>
    <form method="POST" action="/record">
        <button type="submit">I agree to participate</button>
    </form>
    """

@app.route("/record", methods=["POST"])
def record():
    ip = request.remote_addr
    VISITS.append({
        "ip": ip,
        "time": datetime.now(timezone.utc).isoformat()
    })
    return "Thank you! Your test is complete."

@app.route("/dashboard")
def dashboard():
    from flask import Response
    auth = request.authorization

    if not auth or auth.password != PASSWORD:
        return Response(
            "Login required", 401,
            {"WWW-Authenticate": 'Basic realm="Dashboard"'}
        )

    return render_template_string("""
    <h2>IP Test Results</h2>
    {% for v in visits %}
      <p>{{ v.ip }} - {{ v.time }}</p>
    {% endfor %}
    """, visits=VISITS)
