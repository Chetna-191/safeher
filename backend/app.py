from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from dotenv import load_dotenv
import os
from twilio_helper import make_emergency_calls, send_location_sms

load_dotenv()

app = Flask(__name__)
CORS(app)

# ── Serve index.html ──
@app.route('/')
@app.route('/index.html')
def home_page():
    return send_from_directory(
        os.path.join('..', 'frontend', 'templates'), 
        'index.html'
    )

# ── Serve dashboard.html ──
@app.route('/dashboard')
@app.route('/dashboard.html')
def dashboard():
    return send_from_directory(
        os.path.join('..', 'frontend', 'templates'), 
        'dashboard.html'
    )

# ── Serve static files (both local and Vercel routes) ──
@app.route('/manifest.json')
@app.route('/api/manifest.json')
def serve_manifest():
    return send_from_directory(os.path.join('..'), 'manifest.json')

@app.route('/favicon.png')
@app.route('/api/favicon.png')
def serve_favicon():
    return send_from_directory(os.path.join('..'), 'favicon.png')

@app.route('/service-worker.js')
@app.route('/api/service-worker.js')
def serve_sw():
    return send_from_directory(os.path.join('..'), 'service-worker.js')

@app.route('/icon-192.png')
@app.route('/api/icon-192.png')
def serve_icon192():
    return send_from_directory(os.path.join('..'), 'icon-192.png')

@app.route('/icon-512.png')
@app.route('/api/icon-512.png')
def serve_icon512():
    return send_from_directory(os.path.join('..'), 'icon-512.png')

# ── Backend status check ──
@app.route('/api/status', methods=['GET'])
def status():
    return jsonify({
        "status": "SafeHer backend is running",
        "version": "1.0"
    })

# ── Main SOS route ──
@app.route('/api/trigger-sos', methods=['POST'])
def trigger_sos():
    try:
        data = request.get_json(silent=True) or {}
        latitude  = data.get('latitude', 'Unknown')
        longitude = data.get('longitude', 'Unknown')
        contacts  = data.get('contacts') or []

        print(f"\nSOS TRIGGERED!")
        print(f"Location: {latitude}, {longitude}")

        call_results = make_emergency_calls(extra_contacts=contacts)
        sms_results  = send_location_sms(latitude, longitude, extra_contacts=contacts)

        return jsonify({
            "success": True,
            "message": "SOS activated!",
            "calls": call_results,
            "sms": sms_results
        })

    except Exception as e:
        print(f"Error: {e}")
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500

# ── Cancel SOS route ──
@app.route('/api/cancel-sos', methods=['POST'])
def cancel_sos():
    print("SOS Cancelled - user is safe")
    return jsonify({
        "success": True,
        "message": "SOS cancelled"
    })

if __name__ == '__main__':
    print("SafeHer backend starting...")
    app.run(debug=True, port=5000)