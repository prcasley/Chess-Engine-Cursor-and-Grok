#!/usr/bin/env python3
"""
Chess Engine Casley Setup Script
Handles installation and setup of the chess engine.
"""

import sys
import os
import subprocess
import platform


def check_python_version():
    """Check if Python version is compatible."""
    if sys.version_info < (3, 6):
        print("❌ Python 3.6 or higher is required.")
        print(f"   Current version: {sys.version}")
        return False
    print("✅ Python version:", sys.version.split()[0])
    return True


def check_dependencies():
    """Check and install required dependencies."""
    required_packages = [
        ('tkinter', 'tkinter (usually included with Python)'),
        ('PIL', 'Pillow'),
    ]

    missing_packages = []

    # Check tkinter
    try:
        import tkinter
        print("✅ tkinter available")
    except ImportError:
        missing_packages.append(('tkinter', 'tkinter'))

    # Check Pillow
    try:
        from PIL import Image
        print("✅ Pillow available")
    except ImportError:
        missing_packages.append(('Pillow', 'pillow'))

    if missing_packages:
        print("\n📦 Installing missing packages...")
        for package_name, pip_name in missing_packages:
            if package_name == 'tkinter':
                print("ℹ️  tkinter usually comes with Python.")
                print("   On Ubuntu/Debian: sudo apt-get install python3-tk")
                print("   On macOS: Usually included")
                print("   On Windows: Usually included")
            else:
                try:
                    subprocess.check_call([sys.executable, '-m', 'pip', 'install', pip_name])
                    print(f"✅ Installed {package_name}")
                except subprocess.CalledProcessError:
                    print(f"❌ Failed to install {package_name}")
                    return False

    return True


def create_desktop_shortcut():
    """Create desktop shortcut for the application."""
    system = platform.system()

    if system == "Windows":
        # Create Windows shortcut
        try:
            import winshell
            from win32com.client import Dispatch

            desktop = winshell.desktop()
            shortcut_path = os.path.join(desktop, "Chess Engine Casley.lnk")

            shell = Dispatch('WScript.Shell')
            shortcut = shell.CreateShortCut(shortcut_path)
            shortcut.Targetpath = os.path.join(os.getcwd(), "run_gui.bat")
            shortcut.WorkingDirectory = os.getcwd()
            shortcut.IconLocation = os.path.join(os.getcwd(), "icons", "chess_icon.ico")
            shortcut.save()

            print(f"✅ Desktop shortcut created: {shortcut_path}")

        except ImportError:
            print("ℹ️  Desktop shortcut creation requires pywin32")
            print("   Install with: pip install pywin32")
        except Exception as e:
            print(f"⚠️  Could not create desktop shortcut: {e}")

    elif system == "Linux":
        # Create Linux desktop entry
        desktop_entry = """[Desktop Entry]
Version=1.0
Type=Application
Name=Chess Engine Casley
Comment=Advanced Chess AI with Multiplayer Support
Exec=""" + os.path.join(os.getcwd(), "run_gui.sh") + """
Icon=""" + os.path.join(os.getcwd(), "icons", "chess_icon.png") + """
Terminal=false
StartupNotify=true
Categories=Game;BoardGame;"""

        desktop_dir = os.path.expanduser("~/.local/share/applications")
        os.makedirs(desktop_dir, exist_ok=True)

        desktop_file = os.path.join(desktop_dir, "chess-engine-casley.desktop")
        with open(desktop_file, 'w') as f:
            f.write(desktop_entry)

        # Make executable
        os.chmod(desktop_file, 0o755)
        print(f"✅ Desktop entry created: {desktop_file}")

    elif system == "Darwin":  # macOS
        print("ℹ️  On macOS, drag the run_gui.sh file to your dock for quick access")


def create_icons():
    """Create application icons if they don't exist."""
    icon_dir = "icons"
    icon_file = os.path.join(icon_dir, "chess_icon.ico")

    if not os.path.exists(icon_file):
        print("🎨 Creating application icons...")
        try:
            import create_icon
            create_icon.create_assets()
            print("✅ Icons created successfully")
        except Exception as e:
            print(f"⚠️  Could not create icons: {e}")
    else:
        print("✅ Icons already exist")


def setup_application():
    """Main setup function."""
    print("♔ Chess Engine Casley v2.0 Setup ♛")
    print("=" * 50)

    # Check Python version
    if not check_python_version():
        return False

    # Check and install dependencies
    if not check_dependencies():
        print("❌ Setup failed - could not install dependencies")
        return False

    # Create icons
    create_icons()

    # Create desktop shortcut
    create_desktop_shortcut()

    print("\n🎉 Setup completed successfully!")
    print("=" * 50)
    print("You can now run the chess engine using:")
    print("• GUI Version: python chess_launcher.py gui")
    print("• CLI Version: python chess_launcher.py cli")
    print("• Multiplayer: python chess_launcher.py multiplayer")
    print("• Or use the desktop shortcut/application launcher")

    print("\n📚 Quick Start:")
    print("1. Run the GUI version for the best experience")
    print("2. Try playing against the AI")
    print("3. Experiment with multiplayer features")
    print("4. Use the analysis tools to improve your game")

    print("\n🔧 For help and more options:")
    print("python chess_launcher.py help")

    return True


if __name__ == "__main__":
    success = setup_application()
    if not success:
        sys.exit(1)

