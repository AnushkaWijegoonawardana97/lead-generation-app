#!/usr/bin/env python3
"""
Run the Lead Generation Dashboard

Usage:
    python run.py

Or use the CLI:
    python cli.py dashboard
"""
from app import create_app

app = create_app()

if __name__ == "__main__":
    print("\n" + "="*50)
    print("Lead Generation Dashboard")
    print("="*50)
    print("\nStarting server at http://127.0.0.1:5000")
    print("Default login: admin / admin")
    print("\nPress Ctrl+C to stop\n")

    app.run(host="127.0.0.1", port=5000, debug=True)
