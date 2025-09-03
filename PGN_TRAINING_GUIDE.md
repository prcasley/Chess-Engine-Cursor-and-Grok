# Chess Engine PGN Training System

## Overview

This comprehensive PGN training system enables you to generate synthetic chess games, process PGN files, and train neural networks following methodologies from ChessMood and Towards Data Science articles.

## Architecture

The system consists of several key components:

1. **PGN Generator** (`src/pgn_generator.py`) - Creates synthetic games and opening databases
2. **PGN Processor** (`src/pgn_processor.py`) - Converts PGN files to neural network training data
3. **Training Pipeline** (`src/training_pipeline.py`) - Trains neural networks on processed data
4. **Launcher** (`pgn_training_launcher.py`) - Unified interface for all operations

## Key Features

### 🎯 Synthetic Game Generation
- Generate games between engines of different skill levels
- Create balanced training datasets
- Include move annotations and evaluations

### 📚 Opening Database Creation
- Famous chess openings (Italian, Sicilian, French, etc.)
- Study positions for opening training
- Structured learning materials

### 🔄 PGN Processing Pipeline
- 18-channel board representation (following Towards Data Science)
- Position evaluation extraction
- Move probability matrices

### 🧠 Neural Network Training
- Convolutional neural network architecture
- Policy and value head training
- Comprehensive evaluation metrics

## Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run Interactive Launcher
```bash
python pgn_training_launcher.py
```

### 3. Generate Training Data
```bash
# Generate 1000 synthetic games
python pgn_training_launcher.py --generate-games 1000

# Create opening database
python pgn_training_launcher.py --generate-openings

# Process PGN files to training data
python pgn_training_launcher.py --process-pgn data/pgn_training/*.pgn
```

### 4. Train Neural Network
```bash
# Train on processed data
python pgn_training_launcher.py --train-model data/training/training_data.npz
```

### 5. Run Complete Pipeline
```bash
# Generate games, process data, and train model
python pgn_training_launcher.py --full-pipeline --games 2000 --epochs 100
```

## Detailed Usage

### Synthetic Game Generation

The system can generate games between engines of different skill levels:

```bash
python -m src.pgn_generator --games 500 --skill-levels beginner intermediate advanced
```

**Parameters:**
- `--games`: Number of games to generate
- `--skill-levels`: Skill levels (beginner, intermediate, advanced, expert)
- `--output`: Custom output filename

### Opening Database

Generate a comprehensive opening database:

```bash
python -m src.pgn_generator --openings
```

Creates `data/pgn_training/famous_openings.pgn` with positions from:
- Italian Game
- Sicilian Defense
- French Defense
- Queen's Gambit
- King's Indian Defense

### PGN Processing

Convert PGN files to neural network training data:

```bash
python -m src.pgn_processor --pgn-files data/pgn_training/*.pgn --max-positions 100000
```

**Features:**
- 18-channel board representation
- Material-based position evaluation
- Move probability matrices
- Automatic train/validation split

### Neural Network Training

Train the chess neural network:

```bash
python -m src.training_pipeline --data data/training/training_data.npz --epochs 50 --batch-size 32
```

**Training Features:**
- Convolutional neural network with residual blocks
- Squeeze-and-Excitation attention
- Policy and value head outputs
- Learning rate scheduling
- Comprehensive metrics tracking

## Data Format

### Board Representation (18 channels)
Following the Towards Data Science methodology:

1. **Piece Placement (12 channels):**
   - Channels 0-5: White pieces (P, N, B, R, Q, K)
   - Channels 6-11: Black pieces (p, n, b, r, q, k)

2. **Additional Features (6 channels):**
   - Channel 12: White kingside castling rights
   - Channel 13: White queenside castling rights
   - Channel 14: Black kingside castling rights
   - Channel 15: Black queenside castling rights
   - Channel 16: En passant square
   - Channel 17: Side to move

### Training Data Structure
- **Board tensors:** (N, 18, 8, 8) shape
- **Policy targets:** (N, 64, 64) move probability matrices
- **Value targets:** (N,) position evaluations (-1 to 1)

## Neural Network Architecture

### Input Processing
- 18-channel 8x8 board representation
- Initial convolution with 5x5 kernel
- Batch normalization

### Residual Blocks
- 8 residual blocks with skip connections
- Squeeze-and-Excitation attention
- 128 filters per layer

### Policy Head
- Outputs 64x64 move probability matrix
- Convolutional layers for pattern recognition
- Softmax activation

### Value Head
- Outputs scalar position evaluation
- Fully connected layers
- Tanh activation (-1 to 1 range)

## Training Methodology

### Loss Functions
- **Policy Loss:** Cross-entropy between predicted and actual move probabilities
- **Value Loss:** Mean squared error between predicted and actual evaluations
- **Combined Loss:** Policy loss + Value loss

### Optimization
- Adam optimizer with weight decay
- Learning rate scheduling (ReduceLROnPlateau)
- Gradient clipping for stability

### Evaluation Metrics
- Training/validation loss tracking
- Policy accuracy
- Value prediction accuracy
- Learning curves visualization

## Integration with Chess Engine

### Loading Trained Models
```python
from src.nn_model import ChessNet

# Load trained model
model = ChessNet()
model.load_state_dict(torch.load('models/chess_net_best.pt'))
model.eval()
```

### Position Evaluation
```python
from src.pgn_processor import PGNProcessor

processor = PGNProcessor()
board_tensor = processor.board_to_tensor(board)

with torch.no_grad():
    policy_output, value_output = model(board_tensor.unsqueeze(0))
```

## Advanced Features

### Custom Training Data
Create custom training datasets:

```python
# Process specific PGN files
python -m src.pgn_processor --pgn-files my_games.pgn master_games.pgn --max-positions 50000
```

### Model Fine-tuning
Fine-tune pre-trained models:

```python
python -m src.training_pipeline --data new_training_data.npz --model-path models/pretrained.pt
```

### Batch Processing
Process large datasets in batches:

```bash
# Process 1M positions
python -m src.pgn_processor --max-positions 1000000 --pgn-files large_dataset.pgn
```

## Performance Optimization

### GPU Training
- Automatic CUDA detection
- Mixed precision training (if supported)
- Gradient accumulation for large batches

### Memory Management
- Efficient data loading with PyTorch DataLoader
- Streaming processing for large PGN files
- Automatic cleanup of intermediate data

## Monitoring and Visualization

### Training Metrics
- Real-time loss tracking
- Learning rate monitoring
- Training/validation curves
- Model checkpointing

### Analysis Tools
- Position evaluation analysis
- Move prediction accuracy
- Training data statistics
- Model performance comparison

## Troubleshooting

### Common Issues

1. **Memory Errors:**
   - Reduce batch size
   - Use gradient accumulation
   - Process data in smaller chunks

2. **CUDA Errors:**
   - Check GPU memory usage
   - Install correct PyTorch CUDA version
   - Use CPU training as fallback

3. **Data Processing Issues:**
   - Validate PGN file format
   - Check file permissions
   - Verify chess library installation

### Debug Mode
Enable detailed logging:

```bash
export PYTHONPATH=src
python -c "import logging; logging.basicConfig(level=logging.DEBUG)"
```

## Future Enhancements

### Planned Features
- **Reinforcement Learning:** Self-play training
- **Advanced Evaluation:** Piece-square tables integration
- **Multi-GPU Training:** Distributed training support
- **Model Compression:** Quantization for deployment
- **Real-time Analysis:** Live game evaluation

### Research Directions
- **AlphaZero-style Training:** Self-play reinforcement learning
- **Opening Book Integration:** Pre-computed opening moves
- **Endgame Database:** Perfect play endgame positions
- **Multi-model Ensembles:** Combining multiple neural networks

## References

1. **Towards Data Science Article:** "Implementing A Deep Learning Chess Engine From Scratch"
   - Convolutional neural network architecture
   - 18-channel board representation
   - Policy and value network training

2. **ChessMood Article:** "The Most Effective Way to Create Chess PGN Files"
   - PGN file creation methodologies
   - Training data generation techniques
   - Game analysis and annotation

## Support

For questions and support:
- Check the training logs for detailed error messages
- Validate input data formats
- Monitor system resources during training
- Use the interactive launcher for guided operation

## License

This training system is part of the Chess Engine Casley project, designed for educational and research purposes in chess AI development.
