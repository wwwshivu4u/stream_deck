# 🔊 Windows Web Volume Control & Cockpit HUD

A self-hosted, touch-optimized web application to control Windows master audio, individual application volumes, shortcuts, hardware telemetry, and open network sockets from any browser on your PC or mobile phone over local Wi-Fi.

---

## ✨ Features & Interactions

- **📱 Installable Progressive Web App (PWA):**
  - Install to your phone's Home Screen or PC desktop for a standalone, full-screen app experience without browser navigation bars.
  - Offline-first shell caching powered by a dedicated Service Worker (`sw.js`) and Web App Manifest (`manifest.json`).
  - High-resolution adaptive icons (192x192, 512x512, and SVG).
- **👆 Touch-First Audio Mixer & Default Perceptual Cubic Curve:**
  - Engineered specifically for **touch-only screens** (phones, tablets, portrait touch monitors): 40–44px tactile hit targets, large mute buttons, thick 6px slider tracks with 16px thumbs, instant press feedback, `touch-action: none` horizontal drag locking, and zero sticky hover states.
  - Tap or click any tile to instantly toggle Mute / Unmute, or slide **LEFT** / **RIGHT** to adjust volume.
  - **Default Perceptual Cubic Volume Curve:** Every Windows application uses the smooth Spotify-style cubic audio taper $(\text{amplitude} = (\text{slider}/100)^3)$ by default so slider movement feels uniform and natural to human hearing across the full 0–100% range.
- **📱 Android Home Screen Slidable Panels & Custom Widgets (`Pages` Layout):**
  - Switch layouts anytime across all screen sizes between **📱 Pages** (slidable full-width Android home screen), **🎵 Apps**, **⚡ Deck**, and **⊞ Split**.
  - Swipe horizontally between full-width **Applications**, **Quick Actions**, and **Custom Home Widget Panels** (`＋ Add Panel` dock button with page indicator dots).
  - Add & customize **Android-style Widgets** inside any custom panel: **🔥 Popular Apps** (1-tap launch or live audio mix + mute), **⚡ Quick Shortcuts**, **🎵 Media & Spotify Player**, **🎛️ Volume Presets** (`0%`–`100%` + Mic/Deafen), **📊 PC Vitals**, and **⏱️ Focus & Byte** (`panels.json` + `localStorage` persistence).
- **📁 Application Grouping & Submenu View:**
  - Automatically bundles multi-stream apps (such as multiple browser audio tabs or Discord streams) into interactive Folder cards.
  - Tapping a folder card opens a dedicated Submenu View displaying a Group Master Volume slider and individual sub-streams, eliminating clutter and vertical scrolling.
- **📐 Device-Adaptive Zero-Scroll Multi-Column Layout:**
  - Applications list dynamically measures the available vertical space on any device (desktop, tablet, mobile, or rotated screen).
  - Starts with 1 full-width column (100% width) filling top-to-bottom.
  - When the first column's vertical space fills up, it automatically adds a 2nd column at 50% width.
  - When the 2nd column is full, it expands to 3 columns at 33.33% width, guaranteeing zero vertical scrolling.
- **🔀 Smart Applications Sorting:**
  - Quickly sort running applications by:
    - **Name:** Alphabetical order.
    - **PID:** Process identifier.
    - **🔥 Most Used:** Frequency-based usage ranking with automated weekly reset to keep your active favorites prioritized.
- **🪜 Stepped Volume Control (Off, 5%, 20%, 40%):**
  - Toggle between smooth linear dragging and quantized stepping rates directly in the Applications header:
    - **Off:** Smooth continuous linear dragging (0-100%).
    - **5%:** Precise 5% volume increments.
    - **20%:** Fast 20% steps (`0%`, `20%`, `40%`, `60%`, `80%`, `100%`).
    - **40%:** Broad 40% leaps (`0%`, `40%`, `80%`, `100%`).
  - Tactile haptic tick feedback whenever a step notch is crossed.
  - HUD overlay dynamically displays the active stepping rate (e.g., `• 20% Step`).
  - Persistent preference saved in `localStorage`.
- **⚡ 4:3 Tactile Quick Actions Deck:**
  - Enlarged 4:3 aspect ratio touch pads for instant media controls, PC power actions, and window layouts.
- **🏝️ Dynamic Island with Interactive Standby & Start Menu:**
  - Floating bottom island providing one-tap access to Windows App Launcher, Pomodoro focus timer, AI assistant, and Discord deafen toggle.
  - **Interactive Standby Button:** Styled with an amber warning accent:
    - **Tap:** Instantly enters the Standby HUD.
    - **Hold (650ms):** Toggles the Auto-Standby timer (with live `AUTO` badge indicator and haptic feedback). When deactivated, standby only engages on manual click.
  - Touch-stabilized margin centering to prevent horizontal shifting or overflow on mobile devices.
- **🔌 Active Ports & Socket Security Cockpit:**
  - Real-time listening port scanner displaying local interfaces, PID, protocol, security badge, and full executable paths.
  - **Security Triage Engine:** Automatically flags ports as:
    - `💎 THIS APP`: Server socket owned by this Volume Control instance (self-termination protected).
    - `🚨 SUSPICIOUS / HIGH RISK`: Trojan listeners, backdoor targets, spoofed system executables, or binaries in `Temp`/`Downloads`.
    - `⚠️ LAN EXPOSED`: Development servers or databases listening on `0.0.0.0` accessible across the local network.
    - `🟢 SAFE LOCALHOST`: Developer sockets safely isolated to `127.0.0.1` loopback.
    - `🛡️ SYSTEM`: Core protected Windows kernel sockets (`PID <= 4`, `svchost.exe`, `lsass.exe`).
  - One-click **🛡️ Fix & Secure All** button and individual port killer to terminate hung servers (with protected system process safeguards).
- **🌙 Dim-Lit OLED Standby HUD:**
  - Fullscreen battery-saver HUD with real hardware telemetry (CPU, GPU, RAM, Network sparklines, Power, Uptime).
  - Strict `dvh` zero-scroll layout with subtle OLED anti-burn-in drift.
  - Dual-layer wake guard (600ms debounce delay) preventing accidental click-throughs or double-clicks on home screen buttons upon waking.
- **🐾 Dynamic Roaming Pixel Mascot ("Byte"):**
  - Interactive companion that roams your cockpit, reacts to volume adjustments, sleeps during standby, and levels up with XP.
- **🤖 100% Offline Voice NLP Assistant:**
  - Hands-free natural language voice commands via local rule engine or local Ollama AI.
- **🔒 100% Offline & Private:**
  - Zero external CDNs or cloud trackers. Runs entirely on your local machine and local home router.

---

## 🔒 Security & Privacy Notice

- **Home Wi-Fi Usage (Default):** Running with `--host 0.0.0.0` allows your phone, tablet, and PC to communicate over your local private Wi-Fi network.
- **Public Wi-Fi (Coffee Shops, Airports, Shared Networks):** Because the local dashboard does not require a password, anyone on the same unsegmented network could potentially access the web interface. When on public Wi-Fi, run the server with loopback isolation:
  ```powershell
  python server.py --host 127.0.0.1 --port 5000
  ```
- **Local Certificates & Data:** Runtime SSL certificates (`certs/`) and personal notes (`notes.json`) are excluded from version control via `.gitignore`.
- **System Safety Safeguard:** Process termination endpoints refuse to terminate core Windows kernel processes (`PID <= 4`, `csrss.exe`, `lsass.exe`, `services.exe`) to prevent accidental system instability.

---

## 🚀 Quick Start

### 1. Requirements & Setup
Ensure you have Python 3.10+ installed on Windows. Install dependencies:

```powershell
pip install -r requirements.txt
```

### 2. Launch the Server
Double-click **`run.bat`** (or execute from PowerShell):

```powershell
python server.py --host 0.0.0.0 --port 5000
```

For secure HTTPS (recommended for mobile PWA camera/audio permissions):
```powershell
python server.py --host 0.0.0.0 --port 5000 --ssl
```

### 3. Connect
* **On this PC:** Open [`http://localhost:5000`](http://localhost:5000)
* **On your Phone:** Ensure your phone is connected to the same Wi-Fi router, then open the displayed phone URL (e.g. `http://192.168.0.x:5000`) or scan the QR code from the PC monitor.

---

## 🛠️ Project Structure

```text
volume_control/
├── AudioEngine.cs           # Native Windows WASAPI interop (C#)
├── AudioEngine.exe          # Compiled high-performance audio engine
├── audio_manager.py         # Python bridge & volume cache module
├── audio.py                 # Compatibility alias
├── system_controller.py     # Hardware monitor, Win32 window manager & port security audit
├── shortcuts_manager.py     # Custom shortcuts & macros manager
├── shortcuts.json           # Persistent default shortcuts storage
├── app_launcher.py          # Windows App Launcher & Start Menu scanner
├── notes_manager.py         # Granular brain dump notes engine
├── nlp_agent.py             # 100% local Natural Language Processing agent
├── server.py                # FastAPI local server with PWA routes & security breakdown
├── build.bat                # Recompiles AudioEngine.cs via .NET csc.exe
├── run.bat                  # One-click startup script (HTTP)
├── run_ssl.bat              # One-click startup script (HTTPS)
├── test_ports_security.py   # Unit tests for port triage & security engine
├── test_spotify_volume.py   # Unit tests for Spotify perceptual volume curves
├── requirements.txt         # Python dependencies
├── static/
│   ├── index.html           # Cockpit HUD, Standby mode & UI markup
│   ├── style.css            # Tactile styling, dynamic columns, and zero-scroll layout
│   ├── app.js               # Reactive client state, gesture tracking & WebSocket sync
│   ├── manifest.json        # PWA Web App Manifest
│   ├── sw.js                # PWA Service Worker for offline shell caching
│   ├── icon.svg             # Scalable vector app icon
│   ├── icon-192.png         # 192x192 PWA app icon
│   └── icon-512.png         # 512x512 PWA app icon
└── README.md                # Documentation
```
