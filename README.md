<div align="center">

# SafeHer — Women's Safety SOS App

**Your safety, one tap away.**  
A calm, mobile-first Women's Safety Progressive Web App (PWA) designed for instant emergency response, continuous live GPS sharing, discreet stealth protection, and audio evidence recording.

[![Live Demo](https://img.shields.io/badge/Live%20Demo-Vercel-E9D94A?style=for-the-badge&logo=vercel&logoColor=6B4F3F)](https://safeher-beta-azure.vercel.app/)
[![Python](https://img.shields.io/badge/Python-Flask%203.1.3-6B4F3F?style=for-the-badge&logo=flask&logoColor=FAF6E8)](https://flask.palletsprojects.com/)
[![PWA Ready](https://img.shields.io/badge/PWA-Installable-6B8E6B?style=for-the-badge&logo=pwa&logoColor=FAF6E8)](#key-features)
[![Leaflet](https://img.shields.io/badge/Maps-Leaflet.js%20%2B%20Overpass-6B4F3F?style=for-the-badge&logo=leaflet&logoColor=E9D94A)](https://leafletjs.com/)

</div>

---

## Why SafeHer?

Most safety apps feel chaotic when every second counts. SafeHer uses a calm, high-contrast **cream (`#FAF6E8`)**, **mocha (`#6B4F3F`)**, and **warm yellow (`#E9D94A`)** interface with large `48px+` tap targets, switching to **terracotta (`#B5654A`)** only during active emergencies and **sage (`#6B8E6B`)** when you're safe.

---

## Key Features

### 1. Guided 4-Step Mobile-First Flow
- **Intro:** Clean overview (*Calls + SMS*, *Live location*, *Audio evidence*) with progress indicators.
- **Quick Setup:** Guided Location + Microphone permission checklist with optional Emergency Contact setup (automatically skipped on returning visits).
- **Home:** Centered pulsing SOS button, live permission/backend status line (`Location ✓ Mic ✓ Backend 🟢`), bottom navigation (**Home**, **Map**, **Evidence**), and a top-right **Settings** slide-up sheet.
- **SOS Active:** 3-second cancellable countdown → live timer, waveform, status checklist, continuous GPS updates, and **I'm Safe** exit.

### 2. Device-Adaptive Triggers
- **Mobile (Shake Trigger):** Uses `DeviceMotionEvent` 3D acceleration magnitude — shake 3 times within 2 seconds to trigger SOS (with iOS permission prompt support).
- **Desktop (Voice Trigger):** Uses the browser's `SpeechRecognition` API to listen for your customizable trigger word (default: `"help"`), plus an optional standalone Python mic listener (`backend/trigger_listener.py`).

### 3. Automated Twilio Alerts + Free 1-Tap Fallback
- **Backend Calls & SMS:** `/api/trigger-sos` uses Twilio to place automated emergency voice calls (`<Say>`) and send plain-text SMS alerts with your Google Maps location link to `.env` contacts and user-saved contacts.
- **1-Tap Call / SMS / WhatsApp Fallback:** If a number is unverified on a Twilio Trial account or the backend is offline, SafeHer automatically reveals direct **Call** (`tel:`), **SMS** (`sms:` in plain ASCII text), and **WhatsApp** (`wa.me`) buttons pre-filled with your live GPS coordinates.

### 4. Duress PIN & Stealth Calculator Mode
- **Safety PINs (SHA-256 Hashed):** Set a **Real PIN** and a **Duress PIN** in Settings (stored as `crypto.subtle.digest` SHA-256 hashes in `localStorage` — never plain text).
  - **Real PIN:** Stops alerts, timer, GPS watch, and audio recording, saves evidence, and calls `/api/cancel-sos`.
  - **Duress PIN (or 3 wrong attempts):** Displays the exact same *"You're safe"* Home screen while silently keeping recording, live GPS tracking, and alerts active in the background (`"duress": true` logged on `/api/trigger-sos`).
- **Discreet Calculator Mode:** One tap on the SOS Active screen turns the UI into a working plain calculator while recording and GPS continue silently. Hold **`=`** (or tap **`=`** 3 times) to return.

### 5. Continuous GPS, Evidence Recording & Police Map
- **Continuous Live Location:** Uses `navigator.geolocation.watchPosition()` during active SOS to update coordinates in real time, with a 1-tap **Copy Live Location** button.
- **Audio Evidence:** Uses `MediaRecorder` to capture audio automatically during SOS, downloads a `.webm` file, and stores playable recordings in `localStorage` under the **Evidence** tab.
- **Nearest Police Stations Map:** Interactive **Leaflet.js** + **OpenStreetMap** + **Overpass API** (with backup mirror) locates police stations within 5 km, sorted closest-first, with Google Maps navigation links.

### 6. PWA & Instant Launch (`/?sos=1`)
- Installable as a standalone phone app via **Install SafeHer App** pop-up (Android `beforeinstallprompt` + iOS Safari Share tip) with offline app-shell caching (`service-worker.js`).
- **Long-Press App Shortcut:** Holding the installed app icon reveals **Instant SOS** (`/?sos=1`) to launch directly into the SOS countdown.
- **iPhone Back Tap Guide:** Built-in Settings card with a copyable `/?sos=1` link to trigger SOS by double-tapping the back of an iPhone via Apple Shortcuts.

---

## Tech Stack

| Layer | Technologies |
| :--- | :--- |
| **Frontend** | HTML5, CSS3 (light card glassmorphism), Vanilla JavaScript, Playfair Display & DM Sans |
| **Browser APIs** | Geolocation (`watchPosition`), `MediaRecorder`, `DeviceMotionEvent`, `SpeechRecognition`, Web Crypto (`SHA-256`), `localStorage` |
| **Maps & Geo** | Leaflet.js `1.9.4`, OpenStreetMap tiles, Overpass API |
| **Backend** | Python, Flask `3.1.3`, `flask-cors`, `python-dotenv`, Twilio REST API (`twilio==9.10.9`) |
| **PWA & Hosting** | Web App Manifest (`manifest.json`), Service Worker (`service-worker.js`), Vercel Serverless (`api/index.py`, `vercel.json`) |

---

## Project Structure

```text
safeher/
├── api/
│   └── index.py                 # Vercel serverless Flask entrypoint
├── backend/
│   ├── app.py                   # Flask routes (/api/status, /api/trigger-sos, /api/cancel-sos)
│   ├── twilio_helper.py         # E.164 normalization, Twilio voice calls & SMS alerts
│   ├── trigger_listener.py      # Optional standalone desktop voice-trigger script
│   └── requirements.txt
├── frontend/
│   └── templates/
│       ├── index.html           # 4-step SafeHer app (Intro → Setup → Home → SOS Active)
│       └── dashboard.html       # Direct Home/App view (/dashboard)
├── docs/                        # Architecture & feature notes
├── manifest.json                # PWA manifest + /?sos=1 Instant SOS shortcut
├── service-worker.js            # Offline app-shell caching (safeher-v3)
├── vercel.json                  # Vercel configuration
└── requirements.txt             # Root Python dependencies
```

---

## Local Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/Chetna-191/safeher.git
   cd safeher
   ```

2. **Create and activate a virtual environment**
   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```

3. **Configure `.env` in the project root**
   ```env
   TWILIO_ACCOUNT_SID=your_twilio_account_sid
   TWILIO_AUTH_TOKEN=your_twilio_auth_token
   TWILIO_PHONE_NUMBER=+1XXXXXXXXXX
   EMERGENCY_CONTACTS=+91XXXXXXXXXX,+91YYYYYYYYYY
   POLICE_NUMBER=+91XXXXXXXXXX
   DEFAULT_COUNTRY_CODE=+91
   ```

4. **Run the Flask server**
   ```powershell
   python backend\app.py
   ```
   Open `http://127.0.0.1:5000/` (or `http://127.0.0.1:5000/dashboard`).

5. *(Optional)* Run the standalone desktop microphone listener in a second terminal:
   ```powershell
   python backend\trigger_listener.py
   ```

---

## Deployment on Vercel

SafeHer is pre-configured for Vercel via `api/index.py` and `vercel.json`.
1. Import the GitHub repository in **Vercel**.
2. Add your Twilio keys (`TWILIO_ACCOUNT_SID`, `TWILIO_AUTH_TOKEN`, `TWILIO_PHONE_NUMBER`, `EMERGENCY_CONTACTS`, `POLICE_NUMBER`, `DEFAULT_COUNTRY_CODE`) under **Project Settings → Environment Variables**.
3. Deploy — HTTPS is provided automatically so Geolocation, Microphone, Motion Sensors, Web Crypto, and PWA installation work on mobile devices.

> **Twilio Trial Note:** On a free Twilio Trial account, Twilio only dials/messages phone numbers verified under **Verified Caller IDs** in Twilio Console. For unverified numbers, SafeHer automatically displays 1-tap **Call / SMS / WhatsApp** fallback buttons on the SOS Active screen.

---

<div align="center">

Built with care by **Chetna** — designed for peace of mind.

</div>
