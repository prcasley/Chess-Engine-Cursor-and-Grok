#!/usr/bin/env python3
"""
Chess Engine Casley - Desktop Application Launcher
Launcher for the traditional desktop GUI version.
"""

import os
import sys
import subprocess
from pathlib import Path

def check_dependencies():
    """Check if required dependencies are installed."""
    required_packages = [
        'numpy', 'pillow', 'tkinter'
    ]

    missing_packages = []
    for package in required_packages:
        try:
            if package == 'tkinter':
                import tkinter
            else:
                __import__(package)
        except ImportError:
            missing_packages.append(package)

    if missing_packages:
        print("⚠️  Missing required packages:")
        for package in missing_packages:
            print(f"   - {package}")
        print("\n📦 Install with: pip install -r requirements.txt")
        return False

    return True

def main():
    """Main launcher function."""
    print("♔ Chess Engine Casley - Desktop Edition ♛")
    print("=" * 50)

    # Check if we're in the right directory
    if not Path('main.py').exists():
        print("❌ Error: main.py not found in current directory")
        print("Please run this script from the chess_engine directory")
        sys.exit(1)

    # Check dependencies
    if not check_dependencies():
        response = input("\n🔧 Install missing packages? (y/n): ").lower().strip()
        if response == 'y':
            print("📦 Installing dependencies...")
            subprocess.run([sys.executable, '-m', 'pip', 'install', '-r', 'requirements.txt'])
        else:
            print("❌ Cannot continue without required packages")
            sys.exit(1)

    # Start the desktop application
    print("\n🖥️  Starting Chess Engine Casley (Desktop)...")
    print("⏹️  Close the window to exit")
    print("-" * 50)

    try:
        # Run the desktop application
        from src.ui import main
        main()
    except KeyboardInterrupt:
        print("\n👋 Chess Engine Casley stopped")
    except Exception as e:
        print(f"\n❌ Error starting application: {e}")
        sys.exit(1)

if __name__ == '__main__':
    main()
