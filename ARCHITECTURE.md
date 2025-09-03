# Chess Engine Casley - Architecture Documentation

## 🏗️ System Architecture Overview

Chess Engine Casley is built with a modular, scalable architecture that supports multiple interfaces, advanced AI integration, and real-time multiplayer functionality. The system is designed for extensibility, performance, and ease of maintenance.

### 🎯 Design Principles

1. **Modularity** - Components are loosely coupled and independently testable
2. **Scalability** - Architecture supports growth in users and features
3. **Performance** - Optimized for speed and resource efficiency
4. **Extensibility** - Easy to add new features and integrate third-party tools
5. **Security** - Built with security best practices from the ground up
6. **Cross-Platform** - Consistent experience across all platforms

---

## 📊 High-Level Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    USER INTERFACES                          │
├─────────────────┬─────────────────┬─────────────────────────┤
│   Enhanced GUI  │  Web Interface  │   CLI Interface        │
│   (Tkinter)     │  (Flask/React)  │   (Terminal)           │
└─────────────────┴─────────────────┴─────────────────────────┘
                          │
┌─────────────────────────────────────────────────────────────┐
│                    API LAYER                                │
├─────────────────┬─────────────────┬─────────────────────────┤
│   REST API      │   WebSocket     │   Internal APIs        │
│   (Flask)       │   (Socket.IO)   │   (Python Modules)     │
└─────────────────┴─────────────────┴─────────────────────────┘
                          │
┌─────────────────────────────────────────────────────────────┐
│                   BUSINESS LOGIC                            │
├─────────────────┬─────────────────┬─────────────────────────┤
│   Game Engine   │   AI System     │   Analysis Engine      │
│   (Core Logic)  │   (NN + Search) │   (Evaluation)         │
└─────────────────┴─────────────────┴─────────────────────────┘
                          │
┌─────────────────────────────────────────────────────────────┐
│                   DATA LAYER                                │
├─────────────────┬─────────────────┬─────────────────────────┤
│   Database      │   File System   │   Neural Networks      │
│   (SQLite/PG)   │   (PGN/Models)  │   (PyTorch Models)     │
└─────────────────┴─────────────────┴─────────────────────────┘
```

---

## 🧩 Core Components

### 1. Game Engine (`src/board.py`, `src/engine.py`)

The heart of the chess engine, responsible for:
- **Board Representation** - 8x8 array with piece objects
- **Move Generation** - Legal move calculation and validation
- **Game Rules** - Castling, en passant, promotion, check/checkmate
- **Position Evaluation** - Material and positional assessment
- **Search Algorithm** - Minimax with alpha-beta pruning

```python
class ChessBoard:
    """Core board representation and game logic"""
    def __init__(self):
        self.board = [[None for _ in range(8)] for _ in range(8)]
        self.current_player = Piece.WHITE
        self.move_history = []
        self.castling_rights = {}
        self.en_passant_target = None
    
    def make_move(self, move: Move) -> bool:
        """Execute a move and update game state"""
        # Validation, execution, and state updates
        
    def get_legal_moves(self, row: int, col: int) -> List[Move]:
        """Generate all legal moves for a piece"""
        # Move generation with rule compliance
```

### 2. Neural Network System (`src/nn_model.py`)

Advanced AI powered by deep learning:
- **Architecture** - CNN with residual blocks and attention
- **Input Representation** - 18-channel board encoding
- **Dual Heads** - Position evaluation and move prediction
- **Training Pipeline** - Supervised learning from master games

```python
class ChessNet(nn.Module):
    """Enhanced CNN for chess position evaluation"""
    def __init__(self, input_channels=18, num_filters=128, blocks=8):
        # Convolutional layers with residual connections
        # Squeeze-and-excitation attention mechanism
        # Policy and value heads for move prediction
    
    def forward(self, x):
        # Forward pass through network
        return policy_output, value_output
```

### 3. Training System (`src/trainer.py`, `src/pgn_loader.py`)

Comprehensive training pipeline for neural networks:
- **Data Loading** - PGN parsing and position extraction
- **Data Processing** - Board encoding and augmentation
- **Training Loop** - Supervised learning with validation
- **Model Management** - Saving, loading, and versioning

```python
class NeuralNetworkTrainer:
    """Advanced trainer for chess neural networks"""
    def train_from_pgn(self, pgn_file, epochs=50, batch_size=64):
        # Load and preprocess training data
        # Create data loaders with proper splitting
        # Training loop with early stopping and checkpoints
        # Performance evaluation and metrics
```

### 4. User Interfaces

#### Enhanced GUI (`src/enhanced_gui.py`)
- **Canvas-Based Board** - Smooth animations and interactions
- **Drag & Drop** - Intuitive piece movement
- **Theme System** - Multiple visual themes
- **Sound Integration** - Audio feedback for moves

#### Web Interface (`web_app.py`)
- **Flask Backend** - RESTful API for game operations
- **Socket.IO Integration** - Real-time multiplayer communication
- **Responsive Design** - Mobile-friendly interface
- **Modern JavaScript** - ES6+ with modular architecture

---

## 🔄 Data Flow Architecture

### Move Processing Pipeline

```
User Input → Input Validation → Move Generation → 
Legal Move Check → Board Update → AI Response → 
Position Evaluation → Interface Update
```

### Training Data Pipeline

```
PGN Files → Game Parsing → Position Extraction → 
Board Encoding → Data Augmentation → Batch Creation → 
Neural Network Training → Model Validation → Model Saving
```

### Multiplayer Communication

```
Client Move → WebSocket → Server Validation → 
Database Update → Broadcast to Players → 
UI Updates → Game State Sync
```

---

## 🧠 AI Architecture Details

### Traditional Search Engine

```python
def minimax(board, depth, alpha, beta, maximizing_player):
    """Minimax algorithm with alpha-beta pruning"""
    if depth == 0 or game_over(board):
        return evaluate_position(board)
    
    if maximizing_player:
        max_eval = float('-inf')
        for move in get_legal_moves(board):
            eval_score = minimax(make_move(board, move), 
                               depth - 1, alpha, beta, False)
            max_eval = max(max_eval, eval_score)
            alpha = max(alpha, eval_score)
            if beta <= alpha:
                break  # Alpha-beta pruning
        return max_eval
    else:
        # Similar logic for minimizing player
```

### Neural Network Integration

```python
class HybridEngine:
    """Combines traditional search with neural network evaluation"""
    def __init__(self):
        self.traditional_engine = ChessEngine()
        self.neural_evaluator = NNEvaluator()
    
    def get_best_move(self, board, time_limit):
        # Use neural network for position evaluation
        # Traditional search for move selection
        # Combine both approaches for optimal play
```

### Position Encoding for Neural Network

```python
def encode_board(board):
    """Convert board to 18-channel tensor"""
    channels = torch.zeros(18, 8, 8)
    
    # Channels 0-11: Piece positions (6 types × 2 colors)
    # Channel 12-13: Attack maps for both colors
    # Channel 14-15: King safety zones
    # Channel 16: En passant targets
    # Channel 17: Castling rights
    
    return channels
```

---

## 🗄️ Database Schema

### Game Storage

```sql
-- Games table
CREATE TABLE games (
    id INTEGER PRIMARY KEY,
    white_player_id INTEGER,
    black_player_id INTEGER,
    result VARCHAR(10),
    pgn_moves TEXT,
    start_time TIMESTAMP,
    end_time TIMESTAMP,
    time_control VARCHAR(50),
    opening_eco VARCHAR(10),
    FOREIGN KEY (white_player_id) REFERENCES players(id),
    FOREIGN KEY (black_player_id) REFERENCES players(id)
);

-- Players table
CREATE TABLE players (
    id INTEGER PRIMARY KEY,
    username VARCHAR(50) UNIQUE,
    email VARCHAR(100),
    rating INTEGER DEFAULT 1200,
    games_played INTEGER DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Positions table (for analysis and training)
CREATE TABLE positions (
    id INTEGER PRIMARY KEY,
    fen VARCHAR(100),
    evaluation FLOAT,
    game_id INTEGER,
    move_number INTEGER,
    FOREIGN KEY (game_id) REFERENCES games(id)
);
```

### Statistics and Analytics

```sql
-- Player statistics
CREATE TABLE player_stats (
    player_id INTEGER PRIMARY KEY,
    wins INTEGER DEFAULT 0,
    losses INTEGER DEFAULT 0,
    draws INTEGER DEFAULT 0,
    rating_peak INTEGER,
    avg_game_length FLOAT,
    favorite_opening VARCHAR(100),
    FOREIGN KEY (player_id) REFERENCES players(id)
);

-- Opening performance
CREATE TABLE opening_stats (
    id INTEGER PRIMARY KEY,
    player_id INTEGER,
    opening_eco VARCHAR(10),
    games_played INTEGER,
    wins INTEGER,
    losses INTEGER,
    draws INTEGER,
    avg_rating_change FLOAT,
    FOREIGN KEY (player_id) REFERENCES players(id)
);
```

---

## 🌐 Network Architecture

### WebSocket Communication

```javascript
class ChessSocket {
    constructor(gameId) {
        this.socket = io();
        this.gameId = gameId;
        this.setupEventListeners();
    }
    
    setupEventListeners() {
        this.socket.on('move_made', (data) => {
            this.updateBoard(data.board);
            this.highlightMove(data.move);
            this.playSound(data.moveType);
        });
        
        this.socket.on('player_joined', (data) => {
            this.updatePlayerList(data.players);
        });
        
        this.socket.on('game_ended', (data) => {
            this.showGameResult(data.result);
        });
    }
    
    makeMove(from, to, promotion = null) {
        this.socket.emit('make_move', {
            game_id: this.gameId,
            move: { from, to, promotion }
        });
    }
}
```

### REST API Endpoints

```python
# Game management
@app.route('/api/games', methods=['POST'])
def create_game():
    """Create a new game"""
    
@app.route('/api/games/<game_id>', methods=['GET'])
def get_game(game_id):
    """Get game state"""
    
@app.route('/api/games/<game_id>/moves', methods=['POST'])
def make_move(game_id):
    """Make a move in the game"""

# Analysis endpoints
@app.route('/api/analyze', methods=['POST'])
def analyze_position():
    """Analyze a chess position"""
    
@app.route('/api/engine/move', methods=['POST'])
def get_engine_move():
    """Get best move from engine"""

# User management
@app.route('/api/users/<user_id>/stats', methods=['GET'])
def get_user_stats(user_id):
    """Get user statistics"""
```

---

## 🔧 Configuration Management

### Environment Configuration

```python
class Config:
    """Application configuration management"""
    
    # Database settings
    DATABASE_URL = os.getenv('DATABASE_URL', 'sqlite:///chess.db')
    
    # Neural network settings
    MODEL_PATH = os.getenv('MODEL_PATH', 'models/chess_net.pth')
    DEVICE = os.getenv('TORCH_DEVICE', 'auto')
    
    # Engine settings
    DEFAULT_DEPTH = int(os.getenv('ENGINE_DEPTH', 4))
    USE_NEURAL_NETWORK = os.getenv('USE_NN', 'True').lower() == 'true'
    
    # Web server settings
    HOST = os.getenv('FLASK_HOST', '127.0.0.1')
    PORT = int(os.getenv('FLASK_PORT', 5000))
    DEBUG = os.getenv('FLASK_DEBUG', 'False').lower() == 'true'
```

### Runtime Configuration

```json
{
    "engine": {
        "search_depth": 4,
        "time_per_move": 5.0,
        "use_opening_book": true,
        "use_endgame_tablebase": true,
        "neural_network_weight": 0.7
    },
    "gui": {
        "theme": "classic",
        "enable_animations": true,
        "animation_speed": 300,
        "show_coordinates": true,
        "highlight_last_move": true
    },
    "multiplayer": {
        "max_games": 100,
        "default_time_control": "10+0",
        "allow_spectators": true,
        "enable_chat": true
    }
}
```

---

## ⚡ Performance Optimizations

### Caching Strategy

```python
class PositionCache:
    """LRU cache for position evaluations"""
    def __init__(self, max_size=10000):
        self.cache = {}
        self.access_order = []
        self.max_size = max_size
    
    def get(self, position_key):
        if position_key in self.cache:
            # Move to end (most recently used)
            self.access_order.remove(position_key)
            self.access_order.append(position_key)
            return self.cache[position_key]
        return None
    
    def put(self, position_key, evaluation):
        if len(self.cache) >= self.max_size:
            # Remove least recently used
            lru_key = self.access_order.pop(0)
            del self.cache[lru_key]
        
        self.cache[position_key] = evaluation
        self.access_order.append(position_key)
```

### Asynchronous Processing

```python
import asyncio
from concurrent.futures import ThreadPoolExecutor

class AsyncChessEngine:
    def __init__(self):
        self.executor = ThreadPoolExecutor(max_workers=4)
    
    async def get_best_move_async(self, board, time_limit):
        """Non-blocking move calculation"""
        loop = asyncio.get_event_loop()
        return await loop.run_in_executor(
            self.executor,
            self.traditional_engine.get_best_move,
            board,
            time_limit
        )
    
    async def analyze_position_async(self, board):
        """Non-blocking position analysis"""
        loop = asyncio.get_event_loop()
        return await loop.run_in_executor(
            self.executor,
            self.analyze_position,
            board
        )
```

---

## 🔒 Security Architecture

### Authentication & Authorization

```python
from functools import wraps
from flask_jwt_extended import JWTManager, jwt_required, get_jwt_identity

def require_auth(f):
    @wraps(f)
    @jwt_required()
    def decorated_function(*args, **kwargs):
        current_user = get_jwt_identity()
        if not current_user:
            return jsonify({'error': 'Authentication required'}), 401
        return f(current_user, *args, **kwargs)
    return decorated_function

@app.route('/api/games', methods=['POST'])
@require_auth
def create_game(current_user):
    """Create game with authentication"""
    pass
```

### Input Validation

```python
from marshmallow import Schema, fields, validate

class MoveSchema(Schema):
    """Validate move input"""
    from_square = fields.Str(required=True, validate=validate.Regexp(r'^[a-h][1-8]$'))
    to_square = fields.Str(required=True, validate=validate.Regexp(r'^[a-h][1-8]$'))
    promotion = fields.Str(validate=validate.OneOf(['q', 'r', 'b', 'n']))

def validate_move_input(request_data):
    schema = MoveSchema()
    try:
        return schema.load(request_data)
    except ValidationError as err:
        raise ValueError(f"Invalid move data: {err.messages}")
```

### Rate Limiting

```python
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address

limiter = Limiter(
    app,
    key_func=get_remote_address,
    default_limits=["200 per day", "50 per hour"]
)

@app.route('/api/engine/move', methods=['POST'])
@limiter.limit("10 per minute")
def get_engine_move():
    """Rate-limited engine move request"""
    pass
```

---

## 🧪 Testing Architecture

### Unit Tests

```python
import unittest
from src.board import ChessBoard, Move, Piece

class TestChessBoard(unittest.TestCase):
    def setUp(self):
        self.board = ChessBoard()
    
    def test_initial_position(self):
        """Test starting position setup"""
        self.assertEqual(self.board.current_player, Piece.WHITE)
        self.assertIsNotNone(self.board.get_piece(0, 0))  # Black rook
        self.assertIsNotNone(self.board.get_piece(7, 7))  # White rook
    
    def test_legal_move_generation(self):
        """Test legal move calculation"""
        moves = self.board.get_legal_moves(6, 4)  # White pawn e2
        self.assertIn(Move((6, 4), (5, 4)), moves)  # e2-e3
        self.assertIn(Move((6, 4), (4, 4)), moves)  # e2-e4
```

### Integration Tests

```python
class TestWebAPI(unittest.TestCase):
    def setUp(self):
        self.app = create_app('testing')
        self.client = self.app.test_client()
    
    def test_create_game(self):
        """Test game creation endpoint"""
        response = self.client.post('/api/games')
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertIn('game_id', data)
    
    def test_make_move(self):
        """Test move making endpoint"""
        # Create game first
        game_response = self.client.post('/api/games')
        game_id = game_response.get_json()['game_id']
        
        # Make move
        move_data = {'from': 'e2', 'to': 'e4'}
        response = self.client.post(f'/api/games/{game_id}/moves', 
                                   json=move_data)
        self.assertEqual(response.status_code, 200)
```

---

## 📊 Monitoring & Logging

### Application Monitoring

```python
import logging
import time
from functools import wraps

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('logs/chess_engine.log'),
        logging.StreamHandler()
    ]
)

def monitor_performance(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        start_time = time.time()
        try:
            result = f(*args, **kwargs)
            execution_time = time.time() - start_time
            logging.info(f"{f.__name__} executed in {execution_time:.3f}s")
            return result
        except Exception as e:
            logging.error(f"Error in {f.__name__}: {str(e)}")
            raise
    return decorated_function
```

### Metrics Collection

```python
class MetricsCollector:
    def __init__(self):
        self.metrics = {
            'games_played': 0,
            'moves_made': 0,
            'engine_evaluations': 0,
            'neural_network_calls': 0,
            'errors': 0
        }
    
    def increment(self, metric_name):
        if metric_name in self.metrics:
            self.metrics[metric_name] += 1
    
    def get_stats(self):
        return self.metrics.copy()

# Global metrics instance
metrics = MetricsCollector()
```

---

## 🔄 Deployment Architecture

### Docker Configuration

```dockerfile
FROM python:3.9-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    g++ \
    && rm -rf /var/lib/apt/lists/*

# Install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Expose port
EXPOSE 5000

# Run application
CMD ["python", "web_app.py"]
```

### Production Configuration

```yaml
# docker-compose.yml
version: '3.8'
services:
  chess-engine:
    build: .
    ports:
      - "5000:5000"
    environment:
      - DATABASE_URL=postgresql://user:pass@db:5432/chess_engine
      - FLASK_ENV=production
    depends_on:
      - db
      - redis
  
  db:
    image: postgres:13
    environment:
      - POSTGRES_DB=chess_engine
      - POSTGRES_USER=chess_user
      - POSTGRES_PASSWORD=secure_password
    volumes:
      - postgres_data:/var/lib/postgresql/data
  
  redis:
    image: redis:6-alpine
    command: redis-server --appendonly yes
    volumes:
      - redis_data:/data

volumes:
  postgres_data:
  redis_data:
```

---

This architecture provides a solid foundation for a scalable, maintainable chess engine with modern features and best practices. The modular design allows for easy extension and modification while maintaining performance and reliability.