"""
Home Screen Panels & Widgets Manager
Persists user-created Android-style home screen panels and embedded widgets
(Popular Apps, Quick Shortcuts, Media Controls, Volume Presets, System Vitals, Focus Timer)
in panels.json so desktop, tablet, and phone clients stay in sync.
"""

import json
import os
from typing import Any, Dict, List

PANELS_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "panels.json")

DEFAULT_POPULAR_APP_IDS = [
    "spotify",
    "discord",
    "chrome",
    "steam",
    "vscode",
    "obs",
    "terminal",
    "explorer",
]

DEFAULT_WIDGET_SHORTCUT_IDS = [
    "media_play_pause",
    "media_next",
    "discord_deafen",
    "take_screenshot",
    "show_desktop",
    "global_mic_mute",
]

DEFAULT_CUSTOM_PANELS: List[Dict[str, Any]] = [
    {
        "id": "home_widgets_1",
        "name": "Home Hub",
        "icon": "📱",
        "widgets": [
            {
                "id": "w_popular_apps_1",
                "type": "popular_apps",
                "title": "Popular Apps",
                "apps": list(DEFAULT_POPULAR_APP_IDS),
            },
            {
                "id": "w_quick_shortcuts_1",
                "type": "quick_shortcuts",
                "title": "Quick Shortcuts",
                "shortcut_ids": list(DEFAULT_WIDGET_SHORTCUT_IDS),
            },
        ],
    }
]


def load_panels() -> List[Dict[str, Any]]:
    if not os.path.exists(PANELS_FILE):
        save_panels(DEFAULT_CUSTOM_PANELS)
        return DEFAULT_CUSTOM_PANELS
    try:
        with open(PANELS_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            if isinstance(data, list):
                return data
            return DEFAULT_CUSTOM_PANELS
    except Exception as e:
        print(f"[Panels Load Error] {e}")
        return DEFAULT_CUSTOM_PANELS


def save_panels(panels: List[Dict[str, Any]]) -> bool:
    try:
        with open(PANELS_FILE, "w", encoding="utf-8") as f:
            json.dump(panels, f, indent=2)
        return True
    except Exception as e:
        print(f"[Panels Save Error] {e}")
        return False
