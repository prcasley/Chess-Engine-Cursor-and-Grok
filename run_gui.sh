#!/bin/bash
# Chess Engine Casley - GUI Launcher (Linux/macOS)

echo ""
echo "============================================"
echo "  ♔ Chess Engine Casley v2.0 ♛"
echo "============================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed."
    echo "Please install Python 3.6+ from https://python.org"
    exit 1
fi

# Check if tkinter is available
python3 -c "import tkinter" &> /dev/null
if [ $? -ne 0 ]; then
    echo "❌ tkinter is not available."
    echo "Installing tkinter..."

    # Try to install tkinter based on the system
    if command -v apt-get &> /dev/null; then
        # Ubuntu/Debian
        sudo apt-get update
        sudo apt-get install -y python3-tk
    elif command -v brew &> /dev/null; then
        # macOS with Homebrew
        echo "On macOS, tkinter should be included with Python from python.org"
        echo "Please reinstall Python from https://python.org"
        exit 1
    elif command -v pacman &> /dev/null; then
        # Arch Linux
        sudo pacman -S tk
    elif command -v dnf &> /dev/null; then
        # Fedora
        sudo dnf install tkinter
    else
        echo "Please install tkinter manually for your system."
        exit 1
    fi
fi

echo "✅ Starting Chess Engine Casley GUI..."
python3 chess_launcher.py gui

echo ""
echo "Thanks for playing Chess Engine Casley!"

