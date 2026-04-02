"""
ALFRED - AI Employee Root Entry Point

This file acts as the WSGI/Gunicorn entry point and can also be run directly.
It imports the Flask app from the dashboard module.

Usage:
    python app.py                        # Run locally
    gunicorn app:app --bind 0.0.0.0:7860 # Production WSGI
"""

import os
import sys
import json
from pathlib import Path
from dotenv import load_dotenv

# Add Watchers directory to path so dashboard.py imports work
WATCHERS_PATH = Path(__file__).resolve().parent / 'AI_Employee_Vault' / 'Watchers'
sys.path.insert(0, str(WATCHERS_PATH))
VAULT_PATH = Path(__file__).resolve().parent / 'AI_Employee_Vault'

# Load the vault env file before reading secrets.
load_dotenv(VAULT_PATH / '.env')

# Set vault path env if not already set
if not os.getenv('VAULT_PATH'):
    os.environ['VAULT_PATH'] = str(VAULT_PATH)

from base_watcher import ensure_runtime_credentials  # noqa: E402

ensure_runtime_credentials(VAULT_PATH)

# Import the Flask app from dashboard
from dashboard import app  # noqa: E402

if __name__ == '__main__':
    port = int(os.getenv('PORT', 7860))
    print(f"ALFRED Dashboard starting on port {port}")
    app.run(host='0.0.0.0', port=port, debug=False)
