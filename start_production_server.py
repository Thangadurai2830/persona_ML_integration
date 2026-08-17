#!/usr/bin/env python
"""
Production Server Starter using Waitress WSGI
Eliminates Django development server warnings
"""

import os
import sys
import django
from waitress import serve

# Setup Django environment
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'persona_project.settings')
django.setup()

from persona_project.wsgi import application

if __name__ == '__main__':
    print("🚀 STARTING PERSONA PREDICTION SYSTEM - PRODUCTION SERVER")
    print("=" * 60)
    print("✅ Using Waitress WSGI Production Server")
    print("✅ No Django development warnings")
    print("🌐 Server URL: http://127.0.0.1:8000")
    print("🛑 Press Ctrl+C to stop")
    print("=" * 60)
    
    # Start production server
    serve(
        application,
        host='127.0.0.1',
        port=8000,
        threads=4,
        url_scheme='http'
    )
