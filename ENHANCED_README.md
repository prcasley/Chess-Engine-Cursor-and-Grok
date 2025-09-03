# Chess Engine Casley - Enhanced Edition

## 🎯 Overview

This is a comprehensive chess application featuring advanced AI, neural network evaluation, multiplayer capabilities, and a modern web interface. The engine has been significantly enhanced with cutting-edge features inspired by chess.com and other professional platforms.

## ✨ Key Features

### 🤖 Advanced AI & Neural Networks
- **Convolutional Neural Network (CNN)** for position evaluation
- **Minimax algorithm** with alpha-beta pruning and quiescence search
- **Transposition tables** for improved performance
- **Move classification** (brilliant, great, good, inaccuracy, mistake, blunder)
- **Self-training** capabilities with reinforcement learning

### 🌐 Modern Web Interface
- **Beautiful, responsive UI** built with Flask and modern HTML/CSS/JS
- **Drag-and-drop** chess board interaction
- **Real-time game updates** with Socket.IO
- **Dark/light theme** support
- **Mobile-friendly** design

### 👥 Enhanced Multiplayer
- **Real-time multiplayer** with WebSocket communication
- **Chat functionality** during games
- **Spectator mode** - watch ongoing games
- **Game rooms** with invite links
- **Draw offers** and resignations
- **Player ratings** and statistics

### 🎮 Game Modes
- **Human vs AI** with adjustable difficulty
- **Human vs Human** local and online
- **AI vs AI** for demonstration
- **Analysis mode** for deep position evaluation
- **Puzzle mode** (planned)
- **Chess variants** (planned: Chess960, Atomic, King of the Hill)

### 📊 Analysis & Training
- **Position analysis** with centipawn evaluations
- **Best move suggestions** from neural network
- **Game review** with detailed move classifications
- **Training data** collection and model improvement
- **Performance metrics** and win rate tracking

## 🚀 Quick Start

### Prerequisites

```bash
# Python 3.8 or higher required
python --version

# Install dependencies
pip install -r requirements.txt
```

### Installation

1. **Clone or download** the project files
2. **Install dependencies**:
   ```bash
   pip install torch torchvision flask flask-socketio
   ```
3. **Run the web application**:
   ```bash
   python web_app.py
   ```
4. **Open your browser** and go to `http://localhost:5000`

### Alternative: Desktop GUI

For the traditional desktop interface:

```bash
python -m src.ui
```

## 🎯 Usage Guide

### Web Interface

1. **Homepage**: Overview of features and quick access to all modes
2. **Play**: Interactive chess board with drag-and-drop
3. **Analysis**: Deep position analysis with AI suggestions
4. **Multiplayer**: Real-time games with other players
5. **Leaderboard**: Track your progress and see rankings

### Neural Network Features

The neural network enhances the AI in several ways:

- **Position Evaluation**: More accurate assessment of board positions
- **Move Prediction**: Better move suggestions and analysis
- **Training**: Continuous improvement through self-play

To enable neural network features:

```python
from src.engine import ChessEngine

# Enable NN evaluation
engine = ChessEngine(max_depth=4, use_nn=True)
```

### Multiplayer Setup

1. **Create Game**: Generate a unique game room
2. **Share Link**: Send the invite link to friends
3. **Join Game**: Enter game code or click invite link
4. **Chat**: Communicate with other players during games
5. **Spectate**: Watch games without playing

## 🏗️ Architecture

### Core Components

```
chess_engine/
├── src/
│   ├── board.py          # Chess board logic and piece movement
│   ├── engine.py         # AI engine with minimax and NN integration
│   ├── evaluator.py      # Move evaluation and classification
│   ├── nn_model.py       # PyTorch neural network implementation
│   ├── trainer.py        # Training and reinforcement learning
│   ├── network.py        # Multiplayer networking (client/server)
│   ├── multiplayer_ui.py # Enhanced multiplayer interface
│   └── gui.py           # Desktop GUI with tkinter
├── templates/           # HTML templates for web interface
├── static/             # CSS, JavaScript, and assets
├── web_app.py          # Flask web application
├── main.py            # Entry point for desktop version
└── requirements.txt    # Python dependencies
```

### Neural Network Architecture

```
Input: 12x8x8 tensor (piece types and colors)
├── Convolutional Layer (64 filters, 3x3)
├── Residual Blocks (4 layers)
├── Policy Head (move probabilities)
└── Value Head (position evaluation)
```

## 🎮 Game Features

### Move Validation
- Complete chess rule implementation
- Special moves: castling, en passant, pawn promotion
- Check and checkmate detection
- Draw conditions: stalemate, threefold repetition

### AI Engine
- **Depth**: Configurable search depth (1-6 recommended)
- **Time Limits**: Adjustable thinking time per move
- **Evaluation**: Material + position bonuses + neural network
- **Opening Book**: Pre-defined opening moves (planned)

### Analysis Tools
- **Centipawn Evaluation**: Position strength in centipawns
- **Best Move**: AI's top recommendation
- **Move Classification**: Brilliant, great, good, etc.
- **Principal Variation**: Best move sequence

## 🔧 Configuration

### Engine Settings

```python
# Configure engine parameters
engine = ChessEngine(
    max_depth=4,                    # Search depth
    use_nn=True,                    # Enable neural network
    nn_model_path="models/chess_net.pth"  # Model file path
)

# Adjust evaluation weights
engine.piece_values = {
    'pawn': 100, 'knight': 320, 'bishop': 330,
    'rook': 500, 'queen': 900, 'king': 20000
}
```

### Web Server Configuration

```python
# Run web server
if __name__ == '__main__':
    socketio.run(app,
        host='0.0.0.0',    # Listen on all interfaces
        port=5000,         # Port number
        debug=True         # Debug mode
    )
```

## 🎯 API Reference

### REST Endpoints

- `GET /api/engine-info` - Get engine information
- `POST /api/new-game` - Create new game
- `GET /api/game/<game_id>` - Get game state
- `POST /api/move/<game_id>` - Make a move
- `GET /api/engine-move/<game_id>` - Get AI move
- `GET /api/analyze/<game_id>` - Analyze position
- `GET /api/games` - List active games

### Socket.IO Events

- `join_game` - Join a game room
- `leave_game` - Leave current game
- `send_message` - Send chat message
- `make_move` - Submit a move
- `resign_game` - Resign from game
- `offer_draw` - Propose a draw

## 🚀 Advanced Features

### Neural Network Training

```python
from src.nn_model import train_nn_model

# Train the neural network
train_nn_model(
    model_path="models/chess_net.pth",
    epochs=10,
    batch_size=32
)
```

### Self-Play Training

```python
from src.trainer import ChessTrainer

trainer = ChessTrainer(engine)
trainer.train_self_play(num_games=1000)
```

### Custom Game Variants

The architecture supports easy addition of chess variants:

```python
# Example: Chess960 (Fischer Random)
class Chess960Board(ChessBoard):
    def __init__(self):
        super().__init__()
        self.randomize_starting_position()

    def randomize_starting_position(self):
        # Implement Chess960 piece placement
        pass
```

## 🔍 Troubleshooting

### Common Issues

1. **Neural Network Not Loading**
   - Ensure PyTorch is installed: `pip install torch torchvision`
   - Check model file exists: `models/chess_net.pth`
   - Verify CUDA installation for GPU acceleration

2. **WebSocket Connection Failed**
   - Check firewall settings
   - Ensure port 5000 is available
   - Verify Socket.IO client version compatibility

3. **Slow Performance**
   - Reduce search depth in engine settings
   - Disable neural network evaluation
   - Close other applications using CPU/GPU

4. **Mobile Display Issues**
   - Ensure viewport meta tag is present
   - Test with different screen sizes
   - Check CSS media queries

### Performance Optimization

```python
# For better performance
engine = ChessEngine(
    max_depth=3,        # Reduce depth
    use_nn=False,       # Disable NN
    time_limit=1.0      # Faster time limits
)
```

## 📈 Future Enhancements

### Planned Features

- **Chess Variants**: Chess960, Atomic, King of the Hill
- **Puzzle Mode**: Interactive chess puzzles with hints
- **Opening Book**: Pre-defined opening sequences
- **Endgame Tablebases**: Perfect play in endgame positions
- **Tournament Mode**: Automated tournaments
- **Game Replay**: Review completed games
- **User Accounts**: Registration and profiles
- **Leaderboards**: Global rankings and statistics

### Contributing

Contributions are welcome! Areas for improvement:

- Neural network architecture optimization
- Additional chess variants implementation
- Mobile app development
- Performance benchmarking
- UI/UX enhancements

## 📄 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- Built upon the original Chess Engine Casley foundation
- Inspired by chess.com, lichess.org, and Stockfish
- Uses PyTorch for neural network implementation
- Flask and Socket.IO for web framework

---

**Enjoy playing chess with advanced AI and modern features!** ♔♛
