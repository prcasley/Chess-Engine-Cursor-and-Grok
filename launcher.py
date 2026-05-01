#!/usr/bin/env python3
"""
Chess Engine Casley - Universal Launcher
A comprehensive launcher for all chess engine interfaces and features.
"""

import os
import sys
import argparse
import subprocess
import webbrowser
from pathlib import Path

# Add src directory to path for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def print_banner():
    """Display the application banner."""
    banner = """
    ♔ ═══════════════════════════════════════════════════ ♛
    ║                                                     ║
    ║            🏆 CHESS ENGINE CASLEY 🏆                ║
    ║                                                     ║
    ║    Advanced AI Chess Engine with Neural Networks    ║
    ║                                                     ║
    ♚ ═══════════════════════════════════════════════════ ♜
    """
    print(banner)
    print("    Version 3.0 - Enhanced Edition with Neural Networks")
    print("    Created for chess enthusiasts and AI researchers\n")

def check_dependencies():
    """Check if required dependencies are installed."""
    required_modules = [
        'torch', 'numpy', 'flask', 'flask_socketio',
        'pillow', 'matplotlib'
    ]

    # Check optional modules separately
    optional_modules = ['chess']

    missing_modules = []

    # Check required modules
    for module in required_modules:
        try:
            __import__(module.replace('-', '_'))
        except ImportError:
            missing_modules.append(module)

    # Check optional modules
    optional_missing = []
    for module in optional_modules:
        try:
            __import__(module.replace('-', '_'))
        except ImportError:
            optional_missing.append(module)

    # Check tkinter separately (standard library)
    try:
        import tkinter
        tkinter.Tk()  # Try to create a Tk instance
    except ImportError:
        missing_modules.append('tkinter')
    except Exception:
        # tkinter is available but may have display issues
        pass

    if missing_modules:
        print("❌ Missing required dependencies:")
        for module in missing_modules:
            print(f"   • {module}")
        print("\n💡 Install missing dependencies with:")
        print("   pip install -r requirements.txt")
        if 'tkinter' in missing_modules:
            print("\n📝 Note: tkinter is part of Python's standard library.")
            print("   On Linux: sudo apt-get install python3-tk")
            print("   On macOS: Usually included with Python")
        print()
        return False

    if optional_missing:
        print("⚠️  Optional dependencies missing (some features may not work):")
        for module in optional_missing:
            print(f"   • {module}")
        print()

    print("✅ Core dependencies are installed")
    return True

def launch_enhanced_gui():
    """Launch the enhanced Tkinter GUI."""
    try:
        print("🚀 Launching Enhanced Desktop GUI...")
        from src.enhanced_gui import run_enhanced_gui
        run_enhanced_gui()
    except ImportError as e:
        print(f"❌ Failed to import enhanced GUI: {e}")
        # Fallback to original GUI
        try:
            print("🔄 Falling back to original GUI...")
            from src.gui import run_gui
            run_gui()
        except ImportError:
            print("❌ GUI components not available")
            return False
    except Exception as e:
        print(f"❌ Error launching GUI: {e}")
        return False
    return True

def launch_web_interface(host='127.0.0.1', port=5000, debug=False):
    """Launch the web interface."""
    try:
        print(f"🌐 Starting web server on http://{host}:{port}")
        
        # Set environment variables
        os.environ['FLASK_HOST'] = host
        os.environ['FLASK_PORT'] = str(port)
        os.environ['FLASK_DEBUG'] = str(debug).lower()
        
        # Import and run web app
        import web_app
        
        # Open browser automatically
        if not debug:
            import threading
            def open_browser():
                import time
                time.sleep(1.5)  # Wait for server to start
                webbrowser.open(f'http://{host}:{port}')
            threading.Thread(target=open_browser, daemon=True).start()
        
        # Start server
        web_app.socketio.run(
            web_app.app,
            host=host,
            port=port,
            debug=debug
        )
        
    except ImportError as e:
        print(f"❌ Failed to import web components: {e}")
        return False
    except Exception as e:
        print(f"❌ Error starting web server: {e}")
        return False
    return True

def launch_cli():
    """Launch the command-line interface."""
    try:
        print("💻 Starting Command Line Interface...")
        print("Type 'help' for available commands\n")
        
        import main
        # The main module will handle the CLI
        
    except ImportError as e:
        print(f"❌ Failed to import CLI components: {e}")
        return False
    except Exception as e:
        print(f"❌ Error starting CLI: {e}")
        return False
    return True

def train_neural_network(pgn_file=None, epochs=10):
    """Train the neural network."""
    try:
        print("🧠 Starting Neural Network Training...")
        
        from src.trainer import NeuralNetworkTrainer
        from src.pgn_loader import create_sample_training_data
        
        trainer = NeuralNetworkTrainer()
        
        if pgn_file:
            print(f"📁 Training from PGN file: {pgn_file}")
            trainer.train_from_pgn(pgn_file, epochs=epochs)
        else:
            print("📊 Creating sample training data...")
            sample_file = create_sample_training_data()
            print(f"🎯 Training with {epochs} epochs on sample data")
            trainer.train_from_pgn(sample_file, epochs=epochs, batch_size=32)
        
        print("✅ Neural network training completed!")
        
    except ImportError as e:
        print(f"❌ Failed to import training components: {e}")
        return False
    except Exception as e:
        print(f"❌ Error during training: {e}")
        return False
    return True

def run_tests():
    """Run the test suite."""
    try:
        print("🧪 Running test suite...")
        
        # Import test modules
        test_dir = Path(__file__).parent / 'tests'
        if test_dir.exists():
            # Run tests using subprocess
            result = subprocess.run([
                sys.executable, '-m', 'pytest', str(test_dir), '-v'
            ], capture_output=True, text=True)
            
            print(result.stdout)
            if result.stderr:
                print("Errors:", result.stderr)
            
            return result.returncode == 0
        else:
            print("⚠️ Test directory not found")
            return False
            
    except Exception as e:
        print(f"❌ Error running tests: {e}")
        return False

def show_system_info():
    """Display system and configuration information."""
    print("🔍 System Information:")
    print(f"   Python Version: {sys.version}")
    print(f"   Platform: {sys.platform}")
    print(f"   Working Directory: {os.getcwd()}")
    
    # Check PyTorch and CUDA
    try:
        import torch
        print(f"   PyTorch Version: {torch.__version__}")
        print(f"   CUDA Available: {torch.cuda.is_available()}")
        if torch.cuda.is_available():
            print(f"   CUDA Version: {torch.version.cuda}")
            print(f"   GPU Count: {torch.cuda.device_count()}")
    except ImportError:
        print("   PyTorch: Not installed")
    
    # Check available memory
    try:
        import psutil
        memory = psutil.virtual_memory()
        print(f"   Available Memory: {memory.available // (1024**3)} GB")
    except ImportError:
        print("   Memory Info: psutil not available")
    
    print()

def interactive_menu():
    """Show interactive menu for interface selection."""
    while True:
        print("\n🎮 Choose your chess experience:")
        print("   1. 🖥️  Enhanced Desktop GUI (Recommended)")
        print("   2. 🌐 Web Interface with Multiplayer")
        print("   3. 💻 Command Line Interface")
        print("   4. 🧠 Train Neural Network")
        print("   5. 🧪 Run Tests")
        print("   6. ℹ️  System Information")
        print("   7. 🧩 Puzzle Trainer")
        print("   8. 🧠 Player Profiling Demo")
        print("   9. 🚪 Exit")
        
        try:
            choice = input("\nEnter your choice (1-9): ").strip()
            
            if choice == '1':
                launch_enhanced_gui()
            elif choice == '2':
                launch_web_interface()
            elif choice == '3':
                launch_cli()
            elif choice == '4':
                pgn_file = input("PGN file path (or press Enter for sample data): ").strip()
                epochs = input("Number of epochs (default 10): ").strip()
                epochs = int(epochs) if epochs else 10
                train_neural_network(pgn_file if pgn_file else None, epochs)
            elif choice == '5':
                run_tests()
            elif choice == '6':
                show_system_info()
            elif choice == '7':
                launch_puzzle_trainer()
            elif choice == '8':
                run_player_profiling_demo()
            elif choice == '9':
                print("👋 Thank you for using Chess Engine Casley!")
                break
            else:
                print("❌ Invalid choice. Please enter 1-9.")
                
        except KeyboardInterrupt:
            print("\n👋 Thank you for using Chess Engine Casley!")
            break
        except Exception as e:
            print(f"❌ Error: {e}")

def main():
    """Main launcher function."""
    parser = argparse.ArgumentParser(
        description='Chess Engine Casley - Universal Launcher',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python launcher.py                    # Interactive menu
  python launcher.py --gui              # Launch desktop GUI
  python launcher.py --web              # Launch web interface
  python launcher.py --cli              # Launch CLI
  python launcher.py --train data.pgn   # Train neural network
  python launcher.py --test             # Run tests
        """
    )
    
    # Interface options
    interface_group = parser.add_mutually_exclusive_group()
    interface_group.add_argument('--gui', action='store_true',
                               help='Launch enhanced desktop GUI')
    interface_group.add_argument('--web', action='store_true',
                               help='Launch web interface')
    interface_group.add_argument('--cli', action='store_true',
                               help='Launch command line interface')
    
    # Training options
    parser.add_argument('--train', metavar='PGN_FILE', nargs='?', const='',
                       help='Train neural network (optionally specify PGN file)')
    parser.add_argument('--epochs', type=int, default=10,
                       help='Number of training epochs (default: 10)')
    
    # Web server options
    parser.add_argument('--host', default='127.0.0.1',
                       help='Web server host (default: 127.0.0.1)')
    parser.add_argument('--port', type=int, default=5000,
                       help='Web server port (default: 5000)')
    parser.add_argument('--debug', action='store_true',
                       help='Enable debug mode for web server')
    
    # Utility options
    parser.add_argument('--test', action='store_true',
                       help='Run test suite')
    parser.add_argument('--info', action='store_true',
                       help='Show system information')
    parser.add_argument('--check-deps', action='store_true',
                       help='Check dependencies and exit')
    parser.add_argument('--pgn-training', action='store_true',
                       help='Launch PGN training system for neural network training')
    
    args = parser.parse_args()
    
    # Always show banner
    print_banner()
    
    # Check dependencies first
    if not check_dependencies():
        if args.check_deps:
            sys.exit(1)
        print("⚠️ Some features may not work properly.")
        response = input("Continue anyway? (y/N): ").strip().lower()
        if response != 'y':
            sys.exit(1)
    
    if args.check_deps:
        print("✅ All dependencies are satisfied!")
        sys.exit(0)
    
    # Handle specific commands
    if args.info:
        show_system_info()
        return
    
    if args.test:
        success = run_tests()
        sys.exit(0 if success else 1)
    
    if args.train is not None:
        pgn_file = args.train if args.train else None
        success = train_neural_network(pgn_file, args.epochs)
        sys.exit(0 if success else 1)

    if args.pgn_training:
        launch_pgn_training()
        return
    
    # Launch interfaces
    if args.gui:
        launch_enhanced_gui()
    elif args.web:
        launch_web_interface(args.host, args.port, args.debug)
    elif args.cli:
        launch_cli()
    else:
        # No specific interface requested - show interactive menu
        interactive_menu()

def launch_puzzle_trainer():
    """Run a tiny built-in puzzle session."""
    try:
        from src.puzzle_system import PuzzleTrainer
        trainer = PuzzleTrainer()
        puzzle = trainer.get_random_puzzle()
        print("\n🧩 Puzzle:", puzzle.prompt)
        print("FEN:", puzzle.fen)
        answer = input("Enter your move in UCI (example: e2e4): ").strip()
        if trainer.check_solution(puzzle, [answer]):
            print("✅ Correct!")
        else:
            print(f"❌ Not quite. Solution: {' '.join(puzzle.solution_uci)}")
    except Exception as e:
        print(f"❌ Puzzle trainer unavailable: {e}")


def run_player_profiling_demo():
    """Capture lightweight player behavior stats for adaptive play experiments."""
    try:
        from src.player_profiler import PlayerProfiler
        profiler = PlayerProfiler()
        pid = input("Player name/id: ").strip() or "guest"
        length = int(input("Last game length (plies): ").strip() or "60")
        blunders = float(input("Blunder rate (0-1): ").strip() or "0.15")
        aggression = float(input("Aggressiveness (0-1): ").strip() or "0.5")
        opening = input("Opening family (e.g., sicilian, london): ").strip() or "unknown"
        profile = profiler.update_player(pid, length, blunders, aggression, opening)
        print("✅ Updated profile:", profile)
    except Exception as e:
        print(f"❌ Player profiling unavailable: {e}")


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\n👋 Thank you for using Chess Engine Casley!")
    except Exception as e:
        print(f"💥 Fatal error: {e}")
        sys.exit(1)
