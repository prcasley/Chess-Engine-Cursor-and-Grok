#!/usr/bin/env python3
"""
Chess Engine Casley Launcher
Provides easy access to both GUI and CLI versions of the chess engine.
"""

import sys
import os
import argparse
from pathlib import Path

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))


def check_dependencies():
    """Check if required dependencies are installed."""
    missing_deps = []

    try:
        import tkinter
    except ImportError:
        missing_deps.append("tkinter (built-in with Python, but may need installation)")

    try:
        from PIL import Image, ImageDraw, ImageFont
    except ImportError:
        missing_deps.append("Pillow (pip install pillow)")

    if missing_deps:
        print("⚠️  Missing dependencies:")
        for dep in missing_deps:
            print(f"   • {dep}")
        print("\nInstall with: pip install pillow")
        print("For tkinter: It's usually included with Python, but may need system installation")
        return False

    return True


def run_gui():
    """Run the GUI version."""
    try:
        from gui import run_gui
        print("🎨 Starting Chess Engine Casley GUI...")
        run_gui()
    except ImportError as e:
        print(f"❌ Error loading GUI: {e}")
        print("Make sure all dependencies are installed.")
    except Exception as e:
        print(f"❌ GUI Error: {e}")


def run_cli():
    """Run the CLI version."""
    try:
        from ui import ChessUI
        print("⌨️  Starting Chess Engine Casley CLI...")
        ui = ChessUI()
        ui.run()
    except ImportError as e:
        print(f"❌ Error loading CLI: {e}")
    except Exception as e:
        print(f"❌ CLI Error: {e}")


def run_multiplayer():
    """Run the multiplayer CLI version."""
    try:
        from multiplayer_ui import run_multiplayer_ui
        print("🌐 Starting Chess Engine Casley Multiplayer...")
        run_multiplayer_ui()
    except ImportError as e:
        print(f"❌ Error loading multiplayer: {e}")
    except Exception as e:
        print(f"❌ Multiplayer Error: {e}")


def run_demo():
    """Run the demo and tests."""
    try:
        import demo
        print("🧪 Running Chess Engine Casley Demo...")
        demo.run_full_demo()
    except ImportError as e:
        print(f"❌ Error loading demo: {e}")
    except Exception as e:
        print(f"❌ Demo Error: {e}")


def create_assets():
    """Create application assets (icons, etc.)."""
    try:
        import create_icon
        print("🎨 Creating Chess Engine Casley Assets...")
        create_icon.create_assets()
    except ImportError as e:
        print(f"❌ Error loading asset creator: {e}")
        print("Make sure Pillow is installed: pip install pillow")
    except Exception as e:
        print(f"❌ Asset creation error: {e}")


def show_help():
    """Show help information."""
    help_text = """
♔ Chess Engine Casley v2.0 - Advanced Chess AI ♛

USAGE:
    python chess_launcher.py [command]

COMMANDS:
    gui          Start the graphical user interface (default)
    cli          Start the command-line interface
    multiplayer  Start the multiplayer interface
    demo         Run demonstration and tests
    assets       Create application icons and assets
    help         Show this help message

EXAMPLES:
    python chess_launcher.py gui          # Start GUI (recommended)
    python chess_launcher.py cli          # Start CLI version
    python chess_launcher.py demo         # Run tests and demo
    python chess_launcher.py assets       # Create icons

FEATURES:
    🎯 Advanced AI with move evaluation
    🎨 Beautiful graphical interface
    🌐 Multiplayer support
    🧠 Self-training capabilities
    📊 Position analysis
    💾 Game saving/loading

REQUIREMENTS:
    • Python 3.6+
    • tkinter (usually included with Python)
    • Pillow (pip install pillow)

For more information, see README.md
"""
    print(help_text)


def main():
    """Main launcher function."""
    parser = argparse.ArgumentParser(description='Chess Engine Casley Launcher')
    parser.add_argument('command', nargs='?', default='gui',
                       choices=['gui', 'cli', 'multiplayer', 'demo', 'assets', 'help'],
                       help='Command to run')
    parser.add_argument('--no-check', action='store_true',
                       help='Skip dependency checking')

    args = parser.parse_args()

    if args.command == 'help':
        show_help()
        return

    # Check dependencies (unless disabled)
    if not args.no_check and not check_dependencies():
        print("\n❌ Please install missing dependencies and try again.")
        return

    # Execute command
    if args.command == 'gui':
        run_gui()
    elif args.command == 'cli':
        run_cli()
    elif args.command == 'multiplayer':
        run_multiplayer()
    elif args.command == 'demo':
        run_demo()
    elif args.command == 'assets':
        create_assets()
    else:
        print(f"❌ Unknown command: {args.command}")
        show_help()


if __name__ == "__main__":
    # Add a nice startup message
    print("♔ Chess Engine Casley v2.0 ♛")
    print("=" * 40)

    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Thanks for playing Chess Engine Casley!")
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        print("Try running with --help for assistance")

