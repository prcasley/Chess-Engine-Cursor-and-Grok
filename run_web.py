#!/usr/bin/env python3
"""
Chess Engine Casley - Web Application Launcher
Quick launcher for the enhanced web-based chess application.
"""

import os
import sys
import subprocess
from pathlib import Path

def check_dependencies():
    """Check if required dependencies are installed."""
    required_packages = [
        'torch', 'flask', 'flask_socketio', 'numpy', 'pillow'
    ]

    missing_packages = []
    for package in required_packages:
        try:
            __import__(package.replace('_', '-'))
        except ImportError:
            missing_packages.append(package)

    if missing_packages:
        print("⚠️  Missing required packages:")
        for package in missing_packages:
            print(f"   - {package}")
        print("\n📦 Install with: pip install -r requirements.txt")
        return False

    return True

def create_directories():
    """Create necessary directories if they don't exist."""
    dirs = [
        'models',
        'templates',
        'static',
        'static/css',
        'static/js',
        'static/images'
    ]

    for dir_path in dirs:
        Path(dir_path).mkdir(parents=True, exist_ok=True)

def main():
    """Main launcher function."""
    print("♔ Chess Engine Casley - Enhanced Edition ♛")
    print("=" * 50)

    # Check if we're in the right directory
    if not Path('web_app.py').exists():
        print("❌ Error: web_app.py not found in current directory")
        print("Please run this script from the chess_engine directory")
        sys.exit(1)

    # Create necessary directories
    create_directories()

    # Check dependencies
    if not check_dependencies():
        response = input("\n🔧 Install missing packages? (y/n): ").lower().strip()
        if response == 'y':
            print("📦 Installing dependencies...")
            subprocess.run([sys.executable, '-m', 'pip', 'install', '-r', 'requirements.txt'])
        else:
            print("❌ Cannot continue without required packages")
            sys.exit(1)

    # Start the web application
    print("\n🚀 Starting Chess Engine Casley...")
    print("🌐 Web interface will be available at: http://localhost:5000")
    print("⏹️  Press Ctrl+C to stop the server")
    print("-" * 50)

    try:
        # Run the web application
        subprocess.run([sys.executable, 'web_app.py'])
    except KeyboardInterrupt:
        print("\n\n👋 Chess Engine Casley stopped")
    except Exception as e:
        print(f"\n❌ Error starting application: {e}")
        sys.exit(1)

if __name__ == '__main__':
    main()
