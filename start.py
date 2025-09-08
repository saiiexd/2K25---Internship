#!/usr/bin/env python3
"""
Production startup script for MBA Performance Prediction System
"""

import subprocess
import sys
import time
import webbrowser
from pathlib import Path

def check_dependencies():
    """Check if required packages are installed"""
    try:
        import fastapi
        import streamlit
        import pandas
        import numpy
        print("✓ All dependencies are installed")
        return True
    except ImportError as e:
        print(f"✗ Missing dependency: {e}")
        print("Install dependencies with: pip install -r requirements.txt")
        return False

def start_api():
    """Start the FastAPI backend"""
    print("Starting API backend...")
    try:
        # Start API in background
        api_process = subprocess.Popen([
            sys.executable, "-m", "uvicorn", "app.main:app", 
            "--host", "0.0.0.0", "--port", "8000"
        ], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        
        # Wait a moment for API to start
        time.sleep(3)
        
        # Check if API is running
        import requests
        try:
            response = requests.get("http://localhost:8000/health", timeout=5)
            if response.status_code == 200:
                print("✓ API backend started successfully!")
                print("   API URL: http://localhost:8000")
                print("   API Docs: http://localhost:8000/docs")
                return api_process
            else:
                print("✗ API failed to start properly")
                return None
        except:
            print("✗ API failed to start properly")
            return None
            
    except Exception as e:
        print(f"✗ Error starting API: {e}")
        return None

def start_dashboard():
    """Start the Streamlit dashboard"""
    print("Starting Streamlit dashboard...")
    try:
        # Start dashboard in background
        dashboard_process = subprocess.Popen([
            sys.executable, "-m", "streamlit", "run", "dashboard/app_v2.py",
            "--server.port", "8501", "--server.address", "0.0.0.0"
        ], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        
        # Wait a moment for dashboard to start
        time.sleep(5)
        
        print("✓ Streamlit dashboard started successfully!")
        print("   Dashboard URL: http://localhost:8501")
        print("   Login: admin / admin123")
        return dashboard_process
        
    except Exception as e:
        print(f"✗ Error starting dashboard: {e}")
        return None

def main():
    """Main startup function"""
    print("=" * 60)
    print("MBA Performance Prediction System")
    print("Production Ready - v2.0")
    print("=" * 60)
    
    # Check dependencies
    if not check_dependencies():
        return
    
    # Check if model file exists
    if not Path("models/final_perf_bucket_model.pkl").exists():
        print("✗ Model file not found: models/final_perf_bucket_model.pkl")
        return
    
    # Start API
    api_process = start_api()
    if not api_process:
        return
    
    # Start dashboard
    dashboard_process = start_dashboard()
    if not dashboard_process:
        api_process.terminate()
        return
    
    print("\n" + "=" * 60)
    print("✓ System started successfully!")
    print("=" * 60)
    print("Dashboard: http://localhost:8501 (admin/admin123)")
    print("API: http://localhost:8000")
    print("API Docs: http://localhost:8000/docs")
    print("\nPress Ctrl+C to stop all services")
    print("=" * 60)
    
    try:
        # Open dashboard in browser
        webbrowser.open("http://localhost:8501")
        
        # Keep processes running
        while True:
            time.sleep(1)
            
    except KeyboardInterrupt:
        print("\nShutting down services...")
        api_process.terminate()
        dashboard_process.terminate()
        print("✓ All services stopped")

if __name__ == "__main__":
    main()
