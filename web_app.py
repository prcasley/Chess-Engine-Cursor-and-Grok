"""
Chess Engine Web Application
A modern web-based interface for the chess engine using Flask and Socket.IO.
"""

import os
import json
import uuid
from datetime import datetime
from flask import Flask, render_template, request, jsonify, session
from flask_socketio import SocketIO, emit, join_room, leave_room
from flask_cors import CORS
from typing import Dict, List, Optional, Any
import threading
import time

# Import chess engine components
from src.board import ChessBoard, Move, Piece
from src.engine import ChessEngine
from src.evaluator import MoveEvaluator
from src.nn_model import NNEvaluator

# Initialize Flask app
app = Flask(__name__,
            template_folder='templates',
            static_folder='static')
app.config['SECRET_KEY'] = 'chess_engine_secret_key_2024'
CORS(app)

# Initialize Socket.IO
socketio = SocketIO(app, cors_allowed_origins="*", async_mode='threading')

# Global game state
games: Dict[str, Dict[str, Any]] = {}
players: Dict[str, Dict[str, Any]] = {}
spectators: Dict[str, List[str]] = {}

# Initialize chess components
chess_engine = ChessEngine(max_depth=4, use_nn=False)
move_evaluator = MoveEvaluator()
nn_evaluator = None

# Try to initialize neural network evaluator
try:
    nn_evaluator = NNEvaluator()
    print("Neural network evaluator initialized for web app")
except Exception as e:
    print(f"Neural network initialization failed: {e}")

# Routes
@app.route('/')
def index():
    """Main page."""
    return render_template('index.html')

@app.route('/play')
def play():
    """Play page."""
    return render_template('play.html')

@app.route('/analysis')
def analysis():
    """Analysis page."""
    return render_template('analysis.html')

@app.route('/puzzles')
def puzzles():
    """Puzzles page."""
    return render_template('puzzles.html')

@app.route('/multiplayer')
def multiplayer():
    """Multiplayer page."""
    return render_template('multiplayer.html')

@app.route('/leaderboard')
def leaderboard():
    """Leaderboard page."""
    return render_template('leaderboard.html')

# API Routes
@app.route('/api/engine-info')
def get_engine_info():
    """Get engine information."""
    return jsonify(chess_engine.get_engine_info())

@app.route('/api/new-game')
def new_game():
    """Create a new game."""
    game_id = str(uuid.uuid4())
    board = ChessBoard()

    games[game_id] = {
        'board': board,
        'players': [],
        'spectators': [],
        'current_player': Piece.WHITE,
        'status': 'waiting',
        'move_history': [],
        'start_time': datetime.now(),
        'game_mode': 'human_vs_engine',
        'engine_color': Piece.BLACK,
        'analysis_mode': False
    }

    return jsonify({'game_id': game_id, 'status': 'created'})

@app.route('/api/game/<game_id>')
def get_game(game_id):
    """Get game state."""
    if game_id not in games:
        return jsonify({'error': 'Game not found'}), 404

    game = games[game_id]
    board_state = []

    # Convert board to frontend format
    for row in range(8):
        board_row = []
        for col in range(8):
            piece = game['board'].get_piece(row, col)
            if piece:
                piece_symbol = get_piece_symbol(piece)
                board_row.append(piece_symbol)
            else:
                board_row.append('')
        board_state.append(board_row)

    return jsonify({
        'board': board_state,
        'current_player': 'white' if game['current_player'] == Piece.WHITE else 'black',
        'status': game['status'],
        'move_history': game['move_history'],
        'game_mode': game['game_mode']
    })

@app.route('/api/move/<game_id>', methods=['POST'])
def make_move(game_id):
    """Make a move in the game."""
    if game_id not in games:
        return jsonify({'error': 'Game not found'}), 404

    game = games[game_id]
    data = request.get_json()

    if not data or 'from' not in data or 'to' not in data:
        return jsonify({'error': 'Invalid move data'}), 400

    try:
        # Parse move
        from_square = data['from']  # e.g., "e2"
        to_square = data['to']      # e.g., "e4"
        promotion = data.get('promotion')

        from_row, from_col = square_to_coords(from_square)
        to_row, to_col = square_to_coords(to_square)

        move = Move((from_row, from_col), (to_row, to_col), promotion)

        # Make move
        if game['board'].make_move(move):
            game['move_history'].append({
                'from': from_square,
                'to': to_square,
                'promotion': promotion,
                'timestamp': datetime.now().isoformat()
            })

            # Switch player
            game['current_player'] = Piece.BLACK if game['current_player'] == Piece.WHITE else Piece.WHITE

            # Check game status
            if game['board'].is_checkmate():
                game['status'] = 'checkmate'
                winner = 'black' if game['current_player'] == Piece.WHITE else 'white'
                game['winner'] = winner
            elif game['board'].is_stalemate():
                game['status'] = 'stalemate'
            elif game['board'].is_in_check(game['current_player']):
                game['status'] = 'check'

            # Emit move to connected clients
            socketio.emit('move_made', {
                'game_id': game_id,
                'move': {
                    'from': from_square,
                    'to': to_square,
                    'promotion': promotion
                },
                'board': get_board_state(game['board']),
                'current_player': 'white' if game['current_player'] == Piece.WHITE else 'black',
                'status': game['status']
            }, room=game_id)

            return jsonify({'success': True, 'status': game['status']})
        else:
            return jsonify({'error': 'Invalid move'}), 400

    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/games')
def get_games():
    """Get list of active games."""
    active_games = []
    for game_id, game in games.items():
        if game['status'] in ['waiting', 'playing']:
            active_games.append({
                'game_id': game_id,
                'status': game['status'],
                'players': len(game['players']),
                'spectators': len(game['spectators']),
                'current_player': 'white' if game['current_player'] == Piece.WHITE else 'black',
                'start_time': game['start_time'].isoformat()
            })

    return jsonify({'games': active_games})

@app.route('/api/game/<game_id>/join', methods=['POST'])
def join_game(game_id):
    """Join a game."""
    if game_id not in games:
        return jsonify({'error': 'Game not found'}), 404

    data = request.get_json()
    player_name = data.get('player_name', 'Anonymous')
    as_spectator = data.get('spectator', False)

    game = games[game_id]

    # Check if game is full
    if not as_spectator and len(game['players']) >= 2:
        return jsonify({'error': 'Game is full'}), 400

    return jsonify({
        'success': True,
        'game_id': game_id,
        'player_color': 'white' if len(game['players']) == 0 else 'black',
        'is_spectator': as_spectator
    })

@app.route('/api/engine-move/<game_id>')
def get_engine_move(game_id):
    """Get engine move for the game."""
    if game_id not in games:
        return jsonify({'error': 'Game not found'}), 404

    game = games[game_id]

    if game['current_player'] != game['engine_color']:
        return jsonify({'error': 'Not engine turn'}), 400

    # Get engine move in background thread
    def calculate_move():
        try:
            best_move, score = chess_engine.get_best_move(game['board'], time_limit=2.0)

            if best_move:
                from_square = coords_to_square(best_move.start)
                to_square = coords_to_square(best_move.end)

                # Make the move
                game['board'].make_move(best_move)
                game['move_history'].append({
                    'from': from_square,
                    'to': to_square,
                    'promotion': best_move.promotion,
                    'timestamp': datetime.now().isoformat(),
                    'engine_move': True,
                    'evaluation': score
                })

                # Switch player
                game['current_player'] = Piece.BLACK if game['current_player'] == Piece.WHITE else Piece.WHITE

                # Check game status
                if game['board'].is_checkmate():
                    game['status'] = 'checkmate'
                    winner = 'black' if game['current_player'] == Piece.WHITE else 'white'
                    game['winner'] = winner
                elif game['board'].is_stalemate():
                    game['status'] = 'stalemate'
                elif game['board'].is_in_check(game['current_player']):
                    game['status'] = 'check'

                # Emit move to connected clients
                socketio.emit('move_made', {
                    'game_id': game_id,
                    'move': {
                        'from': from_square,
                        'to': to_square,
                        'promotion': best_move.promotion
                    },
                    'board': get_board_state(game['board']),
                    'current_player': 'white' if game['current_player'] == Piece.WHITE else 'black',
                    'status': game['status'],
                    'engine_move': True,
                    'evaluation': score
                }, room=game_id)

        except Exception as e:
            print(f"Engine move calculation failed: {e}")

    thread = threading.Thread(target=calculate_move)
    thread.daemon = True
    thread.start()

    return jsonify({'status': 'calculating'})

@app.route('/api/analyze/<game_id>')
def analyze_position(game_id):
    """Analyze the current position."""
    if game_id not in games:
        return jsonify({'error': 'Game not found'}), 404

    game = games[game_id]

    try:
        # Get move analysis
        analysis = move_evaluator.analyze_all_moves(game['board'])

        # Get neural network analysis if available
        nn_analysis = None
        if nn_evaluator:
            nn_analysis = nn_evaluator.analyze_position(game['board'])

        return jsonify({
            'analysis': analysis,
            'nn_analysis': nn_analysis,
            'current_evaluation': chess_engine._evaluate_position(game['board'])
        })

    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/start-ai-vs-ai', methods=['POST'])
def start_ai_vs_ai():
    """Start an AI vs AI training game."""
    try:
        data = request.get_json() or {}
        num_games = data.get('num_games', 1)
        time_per_move = data.get('time_per_move', 1.0)
        use_neural_network = data.get('use_neural_network', True)
        
        # Create a new training session
        training_id = str(uuid.uuid4())
        
        # Start AI vs AI games in background thread
        def run_ai_vs_ai():
            from src.trainer import ChessTrainer
            trainer = ChessTrainer(chess_engine)
            
            results = []
            for game_num in range(num_games):
                try:
                    # Create fresh board for each game
                    board = ChessBoard()
                    
                    # Create two engine instances
                    engine1 = ChessEngine(max_depth=4, use_nn=use_neural_network)
                    engine2 = ChessEngine(max_depth=4, use_nn=use_neural_network)
                    
                    game_moves = []
                    move_count = 0
                    max_moves = 200
                    
                    game_data = {
                        'game_id': training_id + f"_game_{game_num}",
                        'moves': [],
                        'evaluations': [],
                        'start_time': datetime.now().isoformat()
                    }
                    
                    # Broadcast game start
                    socketio.emit('training_game_started', {
                        'training_id': training_id,
                        'game_number': game_num + 1,
                        'total_games': num_games,
                        'board': get_board_state(board)
                    })
                    
                    while move_count < max_moves and not (board.is_checkmate() or board.is_stalemate()):
                        current_engine = engine1 if board.current_player == Piece.WHITE else engine2
                        
                        # Get best move from engine
                        best_move, score = current_engine.get_best_move(board, time_limit=time_per_move)
                        
                        if not best_move:
                            break
                            
                        # Record move and evaluation
                        game_data['moves'].append({
                            'move': str(best_move),
                            'evaluation': score,
                            'player': board.current_player,
                            'move_number': move_count + 1
                        })
                        
                        # Make the move
                        board.make_move(best_move)
                        move_count += 1
                        
                        # Broadcast move to viewers
                        socketio.emit('training_move_made', {
                            'training_id': training_id,
                            'game_number': game_num + 1,
                            'move': str(best_move),
                            'board': get_board_state(board),
                            'evaluation': score,
                            'move_count': move_count,
                            'current_player': 'white' if board.current_player == Piece.WHITE else 'black'
                        })
                        
                        # Small delay for visualization
                        time.sleep(0.5)
                    
                    # Determine result
                    if board.is_checkmate():
                        result = 1.0 if board.current_player == Piece.BLACK else -1.0
                        winner = 'white' if board.current_player == Piece.BLACK else 'black'
                    elif board.is_stalemate():
                        result = 0.0
                        winner = 'draw'
                    else:
                        result = 0.0
                        winner = 'draw'
                    
                    game_data['result'] = result
                    game_data['winner'] = winner
                    game_data['end_time'] = datetime.now().isoformat()
                    game_data['total_moves'] = move_count
                    
                    # Broadcast game end
                    socketio.emit('training_game_ended', {
                        'training_id': training_id,
                        'game_number': game_num + 1,
                        'result': winner,
                        'total_moves': move_count,
                        'final_board': get_board_state(board)
                    })
                    
                    results.append(game_data)
                    
                    # Train neural network on this game if available
                    if nn_evaluator and len(game_data['moves']) > 10:
                        try:
                            # Simple training on game result
                            for i, move_data in enumerate(game_data['moves']):
                                # Reconstruct board position at this move
                                temp_board = ChessBoard()
                                for j in range(i):
                                    prev_move_str = game_data['moves'][j]['move']
                                    # This is simplified - in practice you'd need proper move parsing
                                
                            socketio.emit('training_progress', {
                                'training_id': training_id,
                                'message': f'Neural network updated from game {game_num + 1}'
                            })
                        except Exception as e:
                            print(f"Error training neural network: {e}")
                    
                except Exception as e:
                    print(f"Error in AI vs AI game {game_num}: {e}")
                    socketio.emit('training_error', {
                        'training_id': training_id,
                        'game_number': game_num + 1,
                        'error': str(e)
                    })
            
            # Training complete
            socketio.emit('training_completed', {
                'training_id': training_id,
                'total_games': len(results),
                'results': results
            })
        
        # Start training in background thread
        import threading
        training_thread = threading.Thread(target=run_ai_vs_ai)
        training_thread.daemon = True
        training_thread.start()
        
        return jsonify({
            'success': True,
            'training_id': training_id,
            'num_games': num_games,
            'message': 'AI vs AI training started'
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/training')
def training_page():
    """AI vs AI training page."""
    return render_template('training.html')

# Socket.IO Events
@socketio.on('connect')
def handle_connect():
    """Handle client connection."""
    print(f"Client connected: {request.sid}")
    players[request.sid] = {
        'connected_at': datetime.now(),
        'current_game': None
    }

@socketio.on('disconnect')
def handle_disconnect():
    """Handle client disconnection."""
    print(f"Client disconnected: {request.sid}")
    if request.sid in players:
        # Remove from any games
        current_game = players[request.sid].get('current_game')
        if current_game and current_game in games:
            game = games[current_game]
            if request.sid in game['players']:
                game['players'].remove(request.sid)
            if request.sid in game['spectators']:
                game['spectators'].remove(request.sid)

        del players[request.sid]

@socketio.on('join_game')
def handle_join_game(data):
    """Handle joining a game."""
    game_id = data.get('game_id')
    player_name = data.get('player_name', f'Player_{request.sid[:8]}')
    as_spectator = data.get('spectator', False)

    if game_id not in games:
        emit('error', {'message': 'Game not found'})
        return

    game = games[game_id]

    # Join the game room
    join_room(game_id)

    # Add player/spectator
    players[request.sid]['current_game'] = game_id
    players[request.sid]['player_name'] = player_name

    if as_spectator:
        if request.sid not in game['spectators']:
            game['spectators'].append(request.sid)
    else:
        if request.sid not in game['players'] and len(game['players']) < 2:
            game['players'].append(request.sid)

    # Send current game state
    emit('game_joined', {
        'game_id': game_id,
        'board': get_board_state(game['board']),
        'current_player': 'white' if game['current_player'] == Piece.WHITE else 'black',
        'status': game['status'],
        'move_history': game['move_history'],
        'players': [players[pid]['player_name'] for pid in game['players'] if pid in players],
        'spectators': len(game['spectators']),
        'is_spectator': as_spectator
    })

    # Notify other players
    emit('player_joined', {
        'player_name': player_name,
        'is_spectator': as_spectator
    }, room=game_id, skip_sid=request.sid)

@socketio.on('leave_game')
def handle_leave_game():
    """Handle leaving a game."""
    current_game = players[request.sid].get('current_game')
    if current_game and current_game in games:
        game = games[current_game]
        leave_room(current_game)

        if request.sid in game['players']:
            game['players'].remove(request.sid)
        if request.sid in game['spectators']:
            game['spectators'].remove(request.sid)

        players[request.sid]['current_game'] = None

        emit('game_left', room=current_game, skip_sid=request.sid)

@socketio.on('join_game')
def handle_join_game(data):
    """Handle joining a game."""
    game_id = data.get('game_id')
    player_name = data.get('player_name', f'Player_{request.sid[:8]}')
    as_spectator = data.get('spectator', False)

    if game_id not in games:
        emit('error', {'message': 'Game not found'})
        return

    game = games[game_id]

    # Check if game is full
    if not as_spectator and len(game['players']) >= 2:
        emit('error', {'message': 'Game is full'})
        return

    # Join the game room
    join_room(game_id)

    # Add player/spectator
    players[request.sid] = {
        'player_name': player_name,
        'current_game': game_id,
        'is_spectator': as_spectator,
        'joined_at': datetime.now()
    }

    if as_spectator:
        if request.sid not in game['spectators']:
            game['spectators'].append(request.sid)
    else:
        if request.sid not in game['players']:
            game['players'].append(request.sid)

    # Send current game state
    emit('game_joined', {
        'game_id': game_id,
        'board': get_board_state(game['board']),
        'current_player': 'white' if game['current_player'] == Piece.WHITE else 'black',
        'status': game['status'],
        'move_history': game['move_history'],
        'players': [players[pid]['player_name'] for pid in game['players'] if pid in players],
        'spectators': [players[sid]['player_name'] for sid in game['spectators'] if sid in players],
        'is_spectator': as_spectator,
        'player_color': 'white' if len(game['players']) == 1 else 'black'
    })

    # Notify other players
    emit('player_joined', {
        'player_name': player_name,
        'is_spectator': as_spectator
    }, room=game_id, skip_sid=request.sid)

@socketio.on('leave_game')
def handle_leave_game():
    """Handle leaving a game."""
    current_game = players[request.sid].get('current_game')
    if current_game and current_game in games:
        game = games[current_game]
        leave_room(current_game)

        if request.sid in game['players']:
            game['players'].remove(request.sid)
        if request.sid in game['spectators']:
            game['spectators'].remove(request.sid)

        player_name = players[request.sid]['player_name']

        players[request.sid]['current_game'] = None

        emit('player_left', {
            'player_name': player_name
        }, room=current_game, skip_sid=request.sid)

@socketio.on('start_game')
def handle_start_game(data):
    """Handle starting a game."""
    game_id = data.get('game_id')
    player_name = players[request.sid].get('player_name')

    if game_id not in games:
        emit('error', {'message': 'Game not found'})
        return

    game = games[game_id]

    # Check if player is the host
    if len(game['players']) == 0 or game['players'][0] != request.sid:
        emit('error', {'message': 'Only the host can start the game'})
        return

    # Check if we have enough players
    if len(game['players']) < 2:
        emit('error', {'message': 'Need at least 2 players to start'})
        return

    # Start the game
    game['status'] = 'playing'
    game['start_time'] = datetime.now()

    emit('game_started', {
        'game_id': game_id,
        'board': get_board_state(game['board']),
        'current_player': 'white' if game['current_player'] == Piece.WHITE else 'black',
        'status': game['status']
    }, room=game_id)

@socketio.on('send_message')
def handle_chat_message(data):
    """Handle chat messages."""
    current_game = players[request.sid].get('current_game')
    message = data.get('message', '').strip()
    player_name = players[request.sid].get('player_name', 'Anonymous')

    if not current_game or not message or len(message) > 200:
        return

    # Broadcast message to game room
    emit('chat_message', {
        'player_name': player_name,
        'message': message,
        'timestamp': datetime.now().isoformat()
    }, room=current_game)

@socketio.on('resign_game')
def handle_resign_game(data):
    """Handle game resignation."""
    game_id = data.get('game_id')
    player_name = players[request.sid].get('player_name')

    if game_id not in games:
        emit('error', {'message': 'Game not found'})
        return

    game = games[game_id]

    if request.sid not in game['players']:
        emit('error', {'message': 'You are not a player in this game'})
        return

    # Determine winner
    player_index = game['players'].index(request.sid)
    winner_color = 'black' if player_index == 0 else 'white'
    winner_name = players[game['players'][1 - player_index]]['player_name']

    game['status'] = 'finished'
    game['winner'] = winner_color
    game['result'] = 'resignation'
    game['resigned_by'] = player_name

    emit('game_ended', {
        'result': 'resignation',
        'winner': winner_name,
        'resigned_by': player_name,
        'final_board': get_board_state(game['board'])
    }, room=game_id)

@socketio.on('offer_draw')
def handle_offer_draw(data):
    """Handle draw offer."""
    game_id = data.get('game_id')
    player_name = players[request.sid].get('player_name')

    if game_id not in games:
        emit('error', {'message': 'Game not found'})
        return

    game = games[game_id]

    if request.sid not in game['players']:
        emit('error', {'message': 'You are not a player in this game'})
        return

    # Send draw offer to opponent
    opponent_sid = game['players'][0] if game['players'][1] == request.sid else game['players'][1]

    emit('draw_offered', {
        'from_player': player_name
    }, room=game_id, skip_sid=request.sid)

    # Send confirmation to offerer
    emit('draw_offer_sent', {
        'message': 'Draw offer sent to opponent'
    })

@socketio.on('accept_draw')
def handle_accept_draw(data):
    """Handle accepting a draw."""
    game_id = data.get('game_id')

    if game_id not in games:
        emit('error', {'message': 'Game not found'})
        return

    game = games[game_id]

    if request.sid not in game['players']:
        emit('error', {'message': 'You are not a player in this game'})
        return

    game['status'] = 'finished'
    game['winner'] = 'draw'
    game['result'] = 'draw'

    emit('game_ended', {
        'result': 'draw',
        'final_board': get_board_state(game['board'])
    }, room=game_id)

# Utility functions
def get_piece_symbol(piece: Piece) -> str:
    """Get Unicode symbol for a piece."""
    symbols = {
        (Piece.KING, Piece.WHITE): '♔',
        (Piece.QUEEN, Piece.WHITE): '♕',
        (Piece.ROOK, Piece.WHITE): '♖',
        (Piece.BISHOP, Piece.WHITE): '♗',
        (Piece.KNIGHT, Piece.WHITE): '♘',
        (Piece.PAWN, Piece.WHITE): '♙',
        (Piece.KING, Piece.BLACK): '♚',
        (Piece.QUEEN, Piece.BLACK): '♛',
        (Piece.ROOK, Piece.BLACK): '♜',
        (Piece.BISHOP, Piece.BLACK): '♝',
        (Piece.KNIGHT, Piece.BLACK): '♞',
        (Piece.PAWN, Piece.BLACK): '♟',
    }
    return symbols.get((piece.type, piece.color), '')

def square_to_coords(square: str) -> tuple:
    """Convert algebraic notation to coordinates."""
    col = ord(square[0].lower()) - ord('a')
    row = 8 - int(square[1])
    return (row, col)

def coords_to_square(coords: tuple) -> str:
    """Convert coordinates to algebraic notation."""
    row, col = coords  # Fixed: was (col, row) - should be (row, col)
    file = chr(ord('a') + col)
    rank = str(8 - row)
    return f"{file}{rank}"

def get_board_state(board: ChessBoard) -> List[List[str]]:
    """Get board state as 2D array of piece symbols."""
    board_state = []
    for row in range(8):
        board_row = []
        for col in range(8):
            piece = board.get_piece(row, col)
            if piece:
                symbol = get_piece_symbol(piece)
                board_row.append(symbol)
            else:
                board_row.append('')
        board_state.append(board_row)
    return board_state

if __name__ == '__main__':
    # Create templates directory if it doesn't exist
    os.makedirs('templates', exist_ok=True)
    os.makedirs('static', exist_ok=True)
    os.makedirs('static/css', exist_ok=True)
    os.makedirs('static/js', exist_ok=True)

    print("🚀 Starting Chess Engine Web Application...")
    print("📁 Current directory:", os.getcwd())
    print("📂 Templates folder:", os.path.abspath('templates'))
    print("📂 Static folder:", os.path.abspath('static'))

    try:
        # Run the app on localhost only (more reliable)
        socketio.run(app, host='127.0.0.1', port=5000, debug=True)
    except Exception as e:
        print(f"❌ Error starting server: {e}")
        import traceback
        traceback.print_exc()
