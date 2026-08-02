#!/usr/bin/env python3
"""
ABC XIV Backend API
A proper backend service with a countdown API that any service can call.
"""

from flask import Flask, jsonify, send_from_directory
from flask_cors import CORS
from datetime import datetime, timezone, timedelta
import os

app = Flask(__name__, static_folder='.')
CORS(app)  # Enable CORS so any service can call this API

# ============================================================
# CONFIGURATION
# ============================================================
TARGET_DATE = datetime(2027, 1, 8, 0, 0, 0, tzinfo=timezone(timedelta(hours=5)))
# ============================================================


def compute_countdown():
    """Compute the countdown values from the backend."""
    now = datetime.now(timezone(timedelta(hours=5)))
    diff = TARGET_DATE - now
    total_seconds = max(0, int(diff.total_seconds()))

    return {
        "target": TARGET_DATE.isoformat(),
        "now": now.isoformat(),
        "total_seconds": total_seconds,
        "days": total_seconds // 86400,
        "hours": (total_seconds % 86400) // 3600,
        "minutes": (total_seconds % 3600) // 60,
        "seconds": total_seconds % 60,
        "formatted": {
            "days": str(total_seconds // 86400).zfill(2),
            "hours": str((total_seconds % 86400) // 3600).zfill(2),
            "minutes": str((total_seconds % 3600) // 60).zfill(2),
            "seconds": str(total_seconds % 60).zfill(2)
        }
    }


@app.route('/api/countdown', methods=['GET'])
def countdown():
    """
    GET /api/countdown

    Returns the current countdown to ABC XIV.
    Any service (frontend, mobile app, Discord bot, etc.) can call this.

    Response:
    {
        "target": "2026-08-30T00:00:00+05:00",
        "now": "2026-08-02T12:31:00+05:00",
        "total_seconds": 2378940,
        "days": 27,
        "hours": 11,
        "minutes": 29,
        "seconds": 0,
        "formatted": {
            "days": "27",
            "hours": "11",
            "minutes": "29",
            "seconds": "00"
        }
    }
    """
    return jsonify(compute_countdown())


@app.route('/api/health', methods=['GET'])
def health():
    """Health check endpoint."""
    return jsonify({"status": "ok", "service": "abc-xiv-backend"})


@app.route('/')
def index():
    """Serve the main HTML file."""
    return send_from_directory('.', 'index.html')


@app.route('/<path:filename>')
def static_files(filename):
    """Serve static files (CSS, JS, images)."""
    return send_from_directory('.', filename)


if __name__ == '__main__':
    # Run on all interfaces so external services can reach it
    app.run(host='0.0.0.0', port=5001, debug=False)