<div align="center">

# SafeHer — Women's Safety SOS App

**Your safety, one tap away.**  
A 100% free, mobile-first Women's Safety Progressive Web App (PWA) designed for instant emergency response, 1-tap Police & contact calling, continuous live GPS sharing, discreet duress protection, and audio evidence recording.

[![Live Demo](https://img.shields.io/badge/Live%20Demo-Vercel-E86AA6?style=for-the-badge&logo=vercel&logoColor=F3EEFF)](https://safeher-beta-azure.vercel.app/)
[![Python](https://img.shields.io/badge/Python-Flask%203.1.3-463181?style=for-the-badge&logo=flask&logoColor=F3EEFF)](https://flask.palletsprojects.com/)
[![PWA Ready](https://img.shields.io/badge/PWA-Installable-2C7B91?style=for-the-badge&logo=pwa&logoColor=F3EEFF)](#key-features)
[![Leaflet](https://img.shields.io/badge/Maps-Leaflet.js%20%2B%20Overpass-082674?style=for-the-badge&logo=leaflet&logoColor=9681D9)](https://leafletjs.com/)

</div>

---

## Visual Aesthetic — Night Lily Pond & Galaxy

SafeHer uses a calm, dreamy night-time lily pond palette with high-contrast light text (`#F3EEFF` / `#B9AEE0`) on frosted dark glass (`backdrop-filter: blur(16px)`), `48px+` tap targets, and `@media (prefers-reduced-motion: reduce)` support:
- **Sky & Pond Background:** CSS/SVG-only layered gradient (`#463181` → `#082674` → `#0F4456`), twinkling stars, drifting nebula glows, swaying weeping willows, bobbing lotus/lily pads, and floating fireflies.
- **Lotus SOS Orb:** Glowing lotus-pink (`#E86AA6`) to violet (`#463181`) SOS button and active state, royal-to-lavender (`#3365CA` → `#9681D9`) primary pills, and teal (`#2C7B91`) safe/success states.

---

## Key Features

### 1. First-Time Profile Onboarding & Direct Returning Launch
- **First-Time Users:** Opens directly to **Create Your Profile** with:
  1. **Your Profile:** Name and Phone Number (with pre-filled `+91` prefix).
  2. **Emergency Contacts:** Add as many trusted contacts as you want (with `+91` prefix and inline Remove controls).
  3. **Safety PINs (Optional):** Set a 4-digit **Real PIN** and **Duress PIN** right during setup (or anytime in Settings).
  4. **Quick Permissions:** Non-blocking Location & Microphone access buttons.
- **Returning Users:** Automatically skips onboarding and opens straight to the **SOS ("Tap for help")** Home screen.
- **Persistent Storage (`IndexedDB` + `localStorage`):** Syncs profile, contacts, PIN hashes, trigger word, and setup state to `IndexedDB` (`safeher_db`) with `navigator.storage.persist()` so data survives browser restarts.

### 2. 100% Free 1-Tap Police Call & Personalized Contact Alerts
- **Police Help (1-Tap Live Call):** On SOS activation, SafeHer immediately displays **Call Police (`112`)** and **Women Helpline (`1091`)**, and queries OpenStreetMap/Overpass for the **nearest police station phone number** within 5 km so you can place a live voice call in one tap.
- **Personalized Contact Alerts:** Displays 1-tap **Call** (`tel:`), **SMS** (`sms:` in plain ASCII text), and **WhatsApp** (`wa.me`) buttons for every saved emergency contact, pre-filled with your Name, Phone, and live Google Maps link — completely free with no paid third-party SMS/call service required.

### 3. Device-Adaptive Triggers
- **Mobile (Shake Trigger):** Uses `DeviceMotionEvent` 3D acceleration magnitude — shake 3 times within 2 seconds to trigger SOS (with iOS permission prompt support).
- **Desktop (Voice Trigger):** Uses `SpeechRecognition` to listen for your customizable trigger word (default: `"help"`), plus an optional standalone Python mic listener (`backend/trigger_listener.py`).

### 4. Duress PIN, Discreet Reopen Indicator & Stealth Calculator
- **Safety PINs (SHA-256 Hashed):** Both **Real PIN** and **Duress PIN** are hashed via `crypto.subtle.digest` (`SHA-256`) — never stored in plain text.
  - **Real PIN:** Stops timer, live GPS, and audio recording, saves evidence, calls `/api/cancel-sos`, and returns to Home.
  - **Duress PIN (or 3 wrong attempts):** Shows the identical *"You're safe"* Home screen while silently keeping **audio recording**, **live GPS**, and **background timer** running (`"duress": true` logged on `/api/trigger-sos`). A subtle pulsing lotus dot next to Settings lets you discreetly reopen the active SOS screen anytime to end recording with your Real PIN.
- **Discreet Calculator Mode:** One tap on the SOS Active screen switches to a working plain calculator while recording and GPS continue silently. Hold **`=`** (or tap **`=`** 3 times) to return.

### 5. Continuous GPS, Evidence Recording & Night-Mode Police Map
- **Continuous Live Location:** Uses `navigator.geolocation.watchPosition()` during active SOS, with a 1-tap **Copy Live Location** button.
- **Audio Evidence:** Uses `MediaRecorder` to record audio automatically during SOS, downloads a `.webm` file, and stores playable recordings under the **Evidence** tab.
- **Night-Mode Police Map:** Interactive **Leaflet.js** + **OpenStreetMap** (dark-filtered tiles) + **Overpass API** locates police stations within 5 km, sorted closest-first, with Google Maps navigation links.

### 6. PWA & Instant Launch (`/?sos=1`)
- Installable as a standalone phone app via **Install SafeHer App** pop-up (Android `beforeinstallprompt` + iOS Safari Share tip) with custom app icon (`favicon.png`, `icon-192.png`, `icon-512.png`) and offline caching (`service-worker.js` / `safeher-v5`).
- **Long-Press App Shortcut & iPhone Back Tap:** `/?sos=1` launches directly into the 3-second SOS countdown.

---

## Tech Stack

| Layer | Technologies |
| :--- | :--- |
| **Frontend** | HTML5, CSS3 (Night Lily Pond glassmorphism), Vanilla JavaScript, Playfair Display & DM Sans |
| **Browser APIs** | `IndexedDB` + `StorageManager.persist()`, Geolocation (`watchPosition`), `MediaRecorder`, `DeviceMotionEvent`, `SpeechRecognition`, Web Crypto (`SHA-256`), `localStorage` |
| **Maps & Geo** | Leaflet.js `1.9.4`, OpenStreetMap tiles (dark filter), Overpass API |
| **Backend** | Python, Flask `3.1.3`, `flask-cors`, `python-dotenv` |
| **PWA & Hosting** | Web App Manifest (`manifest.json`), Service Worker (`service-worker.js`), Vercel Serverless (`api/index.py`, `vercel.json`) |

---

## Project Structure

```text
safeher/
├── api/
│   └── index.py                 # Vercel serverless Flask entrypoint
├── backend/
│   ├── app.py                   # Flask routes (/api/status, /api/trigger-sos, /api/cancel-sos)
│   ├── trigger_listener.py      # Optional standalone desktop voice-trigger script
│   └── requirements.txt
├── frontend/
│   └── templates/
│       ├── index.html           # Main SafeHer app (Profile Onboarding → Home → SOS Active)
│       └── dashboard.html       # Direct Home/App view (/dashboard)
├── docs/                        # Architecture & feature notes
├── favicon.png                  # 64x64 app favicon
├── icon-192.png                 # 192x192 PWA icon
├── icon-512.png                 # 512x512 PWA icon
├── manifest.json                # PWA manifest + /?sos=1 Instant SOS shortcut
├── service-worker.js            # Offline app-shell caching (safeher-v5)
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

3. **Run the Flask server** (no paid API keys required!)
   ```powershell
   python backend\app.py
   ```
   Open `http://127.0.0.1:5000/` (or `http://127.0.0.1:5000/dashboard`).

4. *(Optional)* Run the standalone desktop microphone listener in a second terminal:
   ```powershell
   python backend\trigger_listener.py
   ```

---

## Deployment on Vercel

SafeHer is pre-configured for Vercel via `api/index.py` and `vercel.json`.
1. Import the GitHub repository in **Vercel**.
2. Deploy — no external paid credentials are required. HTTPS is provided automatically so Geolocation, Microphone, Motion Sensors, Web Crypto, IndexedDB, and PWA installation work on mobile devices.

---

<div align="center">

Built with care by **Chetna** — designed for peace of mind.

</div>
