# Chess Engine Casley - Setup Guide

Welcome to Chess Engine Casley! This comprehensive setup guide will help you get the advanced chess engine running on your system with all features enabled.

## 🚀 Quick Start

### Prerequisites

- **Python 3.8 or higher** (recommended: Python 3.9+)
- **4GB RAM minimum** (8GB+ recommended for neural network training)
- **2GB free disk space**
- **Modern web browser** (Chrome, Firefox, Safari, Edge)

### 1. Installation

```bash
# Clone the repository (if from Git)
git clone <repository-url>
cd chess_engine

# Or extract the downloaded archive
unzip chess_engine.zip
cd chess_engine

# Install dependencies
pip install -r requirements.txt
```

### 2. Quick Launch Options

#### Desktop GUI (Enhanced Tkinter)
```bash
python -m src.enhanced_gui
```

#### Web Interface
```bash
python web_app.py
```
Then open: http://localhost:5000

#### Command Line Interface
```bash
python main.py
```

---

## 📋 Detailed Setup Instructions

### System Requirements

#### Minimum Requirements
- **OS**: Windows 10, macOS 10.14, or Linux (Ubuntu 18.04+)
- **Python**: 3.8+
- **RAM**: 4GB
- **Storage**: 2GB free space
- **Network**: Internet connection for neural network training data

#### Recommended for Optimal Performance
- **OS**: Latest versions
- **Python**: 3.9 or 3.10
- **RAM**: 8GB+ (for neural network training)
- **GPU**: CUDA-compatible GPU (optional, for faster neural network training)
- **Storage**: SSD with 10GB+ free space

### Dependency Installation

#### Core Dependencies
```bash
pip install numpy>=1.21.0
pip install pillow>=9.0.0
pip install torch>=2.0.0
pip install torchvision>=0.15.0
```

#### Web Interface Dependencies
```bash
pip install flask>=2.3.0
pip install flask-socketio>=5.3.0
pip install flask-cors>=4.0.0
pip install python-socketio>=5.8.0
```

#### Database and Analytics
```bash
pip install sqlalchemy>=2.0.0
pip install pandas>=1.5.0
pip install matplotlib>=3.6.0
```

#### Chess-Specific Libraries
```bash
pip install chess>=1.10.0
pip install python-chess>=0.31.4
```

#### All at Once
```bash
pip install -r requirements.txt
```

### Platform-Specific Setup

#### Windows
```bash
# Install Visual C++ Build Tools if needed
# Download from: https://visualstudio.microsoft.com/visual-cpp-build-tools/

# For GPU support (optional)
pip install torch[cuda] --index-url https://download.pytorch.org/whl/cu118
```

#### macOS
```bash
# Install Xcode Command Line Tools
xcode-select --install

# For Apple Silicon (M1/M2) Macs, use Conda for best performance
conda install pytorch torchvision -c pytorch
```

#### Linux (Ubuntu/Debian)
```bash
# Install system dependencies
sudo apt-get update
sudo apt-get install python3-tk python3-dev build-essential

# For GPU support
pip install torch[cuda] --index-url https://download.pytorch.org/whl/cu118
```

---

## 🎮 Running the Application

### 1. Enhanced Desktop GUI

The enhanced GUI provides the best experience with draggable pieces, animations, and themes.

```bash
python -m src.enhanced_gui
```

**Features:**
- ✨ Smooth drag-and-drop piece movement
- 🎨 Multiple visual themes (Classic, Dark, Neon)
- 🔊 Sound effects and animations
- 🤖 Neural network AI integration
- 📊 Real-time position analysis
- 🏆 Multiple game modes

**Keyboard Shortcuts:**
- `F` - Flip board
- `A` - Analyze position
- `B` - Show best move
- `U` - Undo move
- `T` - Cycle themes
- `Ctrl+N` - New game

### 2. Web Interface

The web interface offers multiplayer capabilities and cross-platform compatibility.

```bash
python web_app.py
```

**Access:** Open http://localhost:5000 in your browser

**Features:**
- 🌐 Real-time multiplayer with Socket.IO
- 💬 In-game chat system
- 📱 Responsive design for mobile devices
- 🎯 Spectator mode
- 🔄 Game reconnection handling
- 📈 Live game statistics

**Multiplayer Setup:**
1. One player hosts a game
2. Share the room code with opponents
3. Players join using the room code
4. Game starts automatically when ready

### 3. Command Line Interface

Perfect for server environments or text-only access.

```bash
python main.py
```

**Available Commands:**
- `move e2 e4` - Make a move
- `analyze` - Analyze current position
- `best` - Show best move
- `undo` - Undo last move
- `new` - Start new game
- `help` - Show help

---

## 🤖 Neural Network Setup

### Training Data

#### Option 1: Download Pre-trained Model
```bash
# Download from releases page or run:
python -c "from src.pgn_loader import create_sample_training_data; create_sample_training_data()"
```

#### Option 2: Train from PGN Files
```bash
# Download Lichess database
python -c "
from src.pgn_loader import PGNLoader
loader = PGNLoader()
loader.download_lichess_database('2023-01', 'blitz')
"

# Train neural network
python -c "
from src.trainer import NeuralNetworkTrainer
trainer = NeuralNetworkTrainer()
trainer.train_from_pgn('data/pgn/lichess_db_blitz_2023-01.pgn')
"
```

### GPU Acceleration (Optional)

For faster neural network training, install CUDA support:

#### NVIDIA GPU Setup
```bash
# Install CUDA toolkit (version 11.8 recommended)
# Download from: https://developer.nvidia.com/cuda-downloads

# Install PyTorch with CUDA support
pip uninstall torch torchvision
pip install torch torchvision --index-url https://download.pytorch.org/whl/cu118

# Verify GPU support
python -c "import torch; print(f'CUDA available: {torch.cuda.is_available()}')"
```

### Training Configuration

Create `training_config.json`:
```json
{
    "model_path": "models/chess_net.pth",
    "batch_size": 64,
    "learning_rate": 0.001,
    "epochs": 50,
    "validation_split": 0.2,
    "early_stopping": true,
    "save_interval": 5
}
```

---

## 🗄️ Database Setup (Optional)

For user profiles, statistics, and game history:

### SQLite (Default)
```bash
# Automatic setup - no configuration needed
python -c "
from src.database import setup_database
setup_database()
"
```

### PostgreSQL (Production)
```bash
# Install PostgreSQL
# Ubuntu: sudo apt-get install postgresql
# macOS: brew install postgresql
# Windows: Download from postgresql.org

# Create database
createdb chess_engine

# Update config
export DATABASE_URL="postgresql://user:password@localhost/chess_engine"

# Initialize
python -c "
from src.database import setup_database
setup_database('postgresql')
"
```

---

## ⚙️ Configuration

### Environment Variables

Create `.env` file in the project root:
```bash
# Database
DATABASE_URL=sqlite:///chess_engine.db

# Neural Network
TORCH_DEVICE=auto  # or 'cpu', 'cuda'
MODEL_PATH=models/chess_net.pth

# Web Server
FLASK_ENV=development
FLASK_DEBUG=True
SECRET_KEY=your-secret-key-here

# Engine Settings
DEFAULT_ENGINE_DEPTH=4
ENABLE_NEURAL_NETWORK=True

# Logging
LOG_LEVEL=INFO
LOG_FILE=logs/chess_engine.log
```

### Game Configuration

Edit `config/game_settings.json`:
```json
{
    "engine": {
        "default_depth": 4,
        "max_depth": 8,
        "use_neural_network": true,
        "time_management": true
    },
    "gui": {
        "default_theme": "classic",
        "enable_animations": true,
        "enable_sounds": true,
        "show_coordinates": true,
        "highlight_moves": true
    },
    "multiplayer": {
        "max_players_per_game": 2,
        "allow_spectators": true,
        "enable_chat": true,
        "reconnection_timeout": 30
    }
}
```

---

## 🧪 Testing the Installation

### Basic Functionality Test
```bash
python -c "
from src.board import ChessBoard
from src.engine import ChessEngine
from src.nn_model import NNEvaluator

print('Testing core functionality...')
board = ChessBoard()
engine = ChessEngine()
print('✓ Core engine working')

try:
    nn_eval = NNEvaluator()
    print('✓ Neural network working')
except Exception as e:
    print(f'⚠ Neural network issue: {e}')

print('✓ All basic tests passed!')
"
```

### Web Interface Test
```bash
python -c "
import requests
import subprocess
import time
import threading

# Start web server in background
def start_server():
    subprocess.run(['python', 'web_app.py'], capture_output=True)

thread = threading.Thread(target=start_server)
thread.daemon = True
thread.start()

time.sleep(3)  # Wait for server to start

try:
    response = requests.get('http://localhost:5000')
    if response.status_code == 200:
        print('✓ Web interface working')
    else:
        print(f'⚠ Web interface issue: {response.status_code}')
except Exception as e:
    print(f'⚠ Web interface error: {e}')
"
```

### Neural Network Test
```bash
python -c "
from src.trainer import NeuralNetworkTrainer
from src.pgn_loader import create_sample_training_data

print('Testing neural network training...')
sample_data = create_sample_training_data()
trainer = NeuralNetworkTrainer()

# Quick training test (1 epoch)
try:
    trainer.train_from_pgn(sample_data, epochs=1, batch_size=32)
    print('✓ Neural network training working')
except Exception as e:
    print(f'⚠ Training issue: {e}')
"
```

---

## 🚨 Troubleshooting

### Common Issues

#### 1. Import Errors
```bash
# Error: ModuleNotFoundError
# Solution: Install missing dependencies
pip install -r requirements.txt

# Error: No module named 'src'
# Solution: Run from project root directory
cd chess_engine
python -m src.enhanced_gui
```

#### 2. Neural Network Issues
```bash
# Error: CUDA out of memory
# Solution: Reduce batch size
export TORCH_BATCH_SIZE=16

# Error: Model not found
# Solution: Create sample model
python -c "from src.pgn_loader import create_sample_training_data; create_sample_training_data()"
```

#### 3. GUI Issues
```bash
# Error: tkinter not found (Linux)
sudo apt-get install python3-tk

# Error: Pillow installation failed
# Ubuntu/Debian:
sudo apt-get install python3-dev libjpeg-dev zlib1g-dev

# macOS:
brew install jpeg
```

#### 4. Web Interface Issues
```bash
# Error: Port 5000 in use
# Solution: Use different port
python web_app.py --port 8080

# Error: Socket.IO connection failed
# Solution: Check firewall and try different port
```

#### 5. Performance Issues
```bash
# Slow performance
# Solutions:
# 1. Reduce engine depth
# 2. Disable neural network temporarily
# 3. Close other applications
# 4. Use SSD storage

# Memory issues
# Solutions:
# 1. Reduce batch size for training
# 2. Close unnecessary programs
# 3. Use swap file (Linux/macOS)
```

### Log Files

Check these locations for detailed error information:
- **Linux/macOS**: `logs/chess_engine.log`
- **Windows**: `logs\chess_engine.log`
- **Console output**: Run with `-v` flag for verbose output

### Getting Help

1. **Check logs** for detailed error messages
2. **Verify Python version**: `python --version` (should be 3.8+)
3. **Verify dependencies**: `pip list | grep torch`
4. **Try safe mode**: Run with minimal features enabled
5. **Report issues** with full error messages and system info

---

## 🎯 Next Steps

After successful setup:

1. **Try the enhanced GUI** - Experience draggable pieces and animations
2. **Start with human vs engine** - Play against the AI
3. **Explore analysis mode** - Analyze positions and get move suggestions
4. **Train neural network** - Improve the AI with your own data
5. **Set up multiplayer** - Play online with friends
6. **Customize settings** - Adjust themes, difficulty, and preferences

### Learning Resources

- **Built-in tutorials** - Access via Help menu
- **Move analysis** - Learn from the engine's evaluations
- **Game database** - Study master games
- **Training mode** - Watch the AI improve over time

---

## 📊 Performance Optimization

### For Training
- Use GPU if available (CUDA)
- Increase batch size on powerful hardware
- Use multiple CPU cores for data loading
- Store training data on SSD

### For Gameplay
- Adjust engine depth based on hardware
- Enable/disable animations based on preference
- Use appropriate time controls
- Close unnecessary background applications

### For Multiplayer
- Stable internet connection
- Allow through firewall
- Use dedicated server for multiple games
- Monitor network latency

---

Enjoy playing Chess Engine Casley! 🏆♟️