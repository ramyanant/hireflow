#!/usr/bin/env python3
"""
HireFlow Pro — Full-Stack Startup Script
Initializes DB and starts Flask server
"""
import os, sys, subprocess, webbrowser, time

BASE = os.path.dirname(os.path.abspath(__file__))
DB   = os.path.join(BASE, 'api', 'db', 'hireflow.db')
API  = os.path.join(BASE, 'api', 'app.py')
PORT = 8080

def banner():
    print("""
╔══════════════════════════════════════════════════════╗
║          HireFlow Pro — HR & ATS Platform            ║
║          Full-Stack · Flask + SQLite3                ║
╚══════════════════════════════════════════════════════╝
""")

def init_db():
    os.makedirs(os.path.join(BASE,'api','db'), exist_ok=True)
    if not os.path.exists(DB):
        print("📦 Initializing database and seeding data…")
        sys.path.insert(0, BASE)
        os.chdir(os.path.join(BASE,'db'))
        from db.init_db import init_db as _init, seed_db
        _init(); seed_db()
        # Copy to API dir
        import shutil
        shutil.copy(os.path.join(BASE,'db','hireflow.db'), DB)
        print("✓ Database ready")
    else:
        print(f"✓ Database exists: {DB}")

if __name__ == '__main__':
    banner()
    init_db()
    print(f"🚀 Starting HireFlow Pro on http://localhost:{PORT}")
    print(f"   Press Ctrl+C to stop\n")
    os.chdir(os.path.join(BASE, 'api'))
    try:
        import app as flask_app
        flask_app.app.run(debug=False, port=PORT, host='0.0.0.0')
    except KeyboardInterrupt:
        print("\n👋 HireFlow Pro stopped.")
