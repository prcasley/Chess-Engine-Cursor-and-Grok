#!/usr/bin/env python3
"""
PGN Training Launcher for Chess Engine
Comprehensive tool for generating PGN files and training neural networks
Based on ChessMood and Towards Data Science methodologies
"""

import os
import sys
import argparse
import subprocess
from pathlib import Path
from typing import List, Dict, Optional


class PGNTrainingLauncher:
    """Launcher for PGN generation and neural network training pipeline."""

    def __init__(self):
        """Initialize the launcher."""
        self.project_root = Path(__file__).parent
        self.data_dir = self.project_root / "data"
        self.models_dir = self.project_root / "models"
        self.pgn_dir = self.data_dir / "pgn_training"

        # Create necessary directories
        self.data_dir.mkdir(exist_ok=True)
        self.models_dir.mkdir(exist_ok=True)
        self.pgn_dir.mkdir(exist_ok=True)

    def run_command(self, command: List[str], cwd: Optional[Path] = None) -> bool:
        """Run a command and return success status.

        Args:
            command: Command to run as list
            cwd: Working directory

        Returns:
            True if command succeeded, False otherwise
        """
        try:
            result = subprocess.run(
                command,
                cwd=cwd or self.project_root,
                capture_output=True,
                text=True,
                check=True
            )
            print(result.stdout)
            return True
        except subprocess.CalledProcessError as e:
            print(f"❌ Command failed: {' '.join(command)}")
            print(f"Error: {e.stderr}")
            return False

    def generate_synthetic_games(self,
                               num_games: int = 100,
                               skill_levels: List[str] = None,
                               output_file: str = None) -> Optional[Path]:
        """Generate synthetic chess games using the engine.

        Args:
            num_games: Number of games to generate
            skill_levels: Skill levels to use
            output_file: Output filename

        Returns:
            Path to generated PGN file or None if failed
        """
        if skill_levels is None:
            skill_levels = ['beginner', 'intermediate', 'advanced']

        print(f"🎯 Generating {num_games} synthetic games...")
        print(f"Skill levels: {', '.join(skill_levels)}")

        command = [
            sys.executable, "-m", "src.pgn_generator",
            "--games", str(num_games),
            "--skill-levels"
        ] + skill_levels

        if output_file:
            command.extend(["--output", output_file])

        if self.run_command(command):
            output_path = self.pgn_dir / (output_file or f"training_games_{num_games}.pgn")
            if output_path.exists():
                print(f"✅ Synthetic games generated: {output_path}")
                return output_path

        print("❌ Failed to generate synthetic games")
        return None

    def generate_opening_database(self) -> Optional[Path]:
        """Generate famous chess openings database.

        Returns:
            Path to generated openings PGN file or None if failed
        """
        print("♟️ Generating famous chess openings database...")

        command = [
            sys.executable, "-m", "src.pgn_generator",
            "--openings"
        ]

        if self.run_command(command):
            output_path = self.pgn_dir / "famous_openings.pgn"
            if output_path.exists():
                print(f"✅ Opening database generated: {output_path}")
                return output_path

        print("❌ Failed to generate opening database")
        return None

    def process_pgn_to_training_data(self,
                                   pgn_files: List[Path],
                                   output_file: str = "training_data.npz",
                                   max_positions: int = 50000) -> Optional[Path]:
        """Process PGN files into neural network training data.

        Args:
            pgn_files: List of PGN files to process
            output_file: Output training data filename
            max_positions: Maximum positions to extract

        Returns:
            Path to training data file or None if failed
        """
        print("🔄 Processing PGN files into training data...")
        print(f"Input files: {len(pgn_files)}")
        print(f"Max positions: {max_positions}")

        command = [
            sys.executable, "-m", "src.pgn_processor",
            "--max-positions", str(max_positions),
            "--output", output_file
        ]

        for pgn_file in pgn_files:
            command.extend(["--pgn-files", str(pgn_file)])

        if self.run_command(command):
            output_path = self.data_dir / "training" / output_file
            if output_path.exists():
                print(f"✅ Training data created: {output_path}")
                return output_path

        print("❌ Failed to process PGN files")
        return None

    def train_neural_network(self,
                           training_data_path: Path,
                           epochs: int = 50,
                           batch_size: int = 32,
                           learning_rate: float = 0.001,
                           model_path: Optional[str] = None) -> Optional[Path]:
        """Train the neural network using processed training data.

        Args:
            training_data_path: Path to training data
            epochs: Number of training epochs
            batch_size: Training batch size
            learning_rate: Learning rate
            model_path: Path to pre-trained model (optional)

        Returns:
            Path to trained model or None if failed
        """
        print("🧠 Training neural network...")
        print(f"Training data: {training_data_path}")
        print(f"Epochs: {epochs}, Batch size: {batch_size}, LR: {learning_rate}")

        command = [
            sys.executable, "-m", "src.training_pipeline",
            "--data", str(training_data_path),
            "--epochs", str(epochs),
            "--batch-size", str(batch_size),
            "--lr", str(learning_rate),
            "--save-dir", str(self.models_dir)
        ]

        if model_path:
            command.extend(["--model-path", model_path])

        if self.run_command(command):
            # Find the best model (look for files ending with _best.pt)
            best_models = list(self.models_dir.glob("*_best.pt"))
            if best_models:
                best_model = max(best_models, key=lambda x: x.stat().st_mtime)
                print(f"✅ Neural network trained: {best_model}")
                return best_model

        print("❌ Neural network training failed")
        return None

    def run_full_pipeline(self,
                         num_games: int = 1000,
                         epochs: int = 50,
                         max_positions: int = 100000) -> bool:
        """Run the complete PGN generation and training pipeline.

        Args:
            num_games: Number of synthetic games to generate
            epochs: Training epochs
            max_positions: Maximum training positions

        Returns:
            True if pipeline completed successfully
        """
        print("🚀 Starting complete PGN training pipeline...")
        print(f"Games: {num_games}, Epochs: {epochs}, Max positions: {max_positions}")
        print("=" * 60)

        # Step 1: Generate synthetic games
        print("\n📝 Step 1: Generating synthetic games...")
        synthetic_pgn = self.generate_synthetic_games(num_games)
        if not synthetic_pgn:
            return False

        # Step 2: Generate opening database
        print("\n📚 Step 2: Generating opening database...")
        openings_pgn = self.generate_opening_database()
        if not openings_pgn:
            return False

        # Step 3: Process PGN files to training data
        print("\n🔄 Step 3: Converting PGN to training data...")
        pgn_files = [synthetic_pgn, openings_pgn]
        training_data = self.process_pgn_to_training_data(
            pgn_files, max_positions=max_positions
        )
        if not training_data:
            return False

        # Step 4: Train neural network
        print("\n🧠 Step 4: Training neural network...")
        trained_model = self.train_neural_network(
            training_data,
            epochs=epochs
        )
        if not trained_model:
            return False

        print("\n🎉 Pipeline completed successfully!")
        print(f"📊 Training data: {training_data}")
        print(f"🤖 Trained model: {trained_model}")
        print("\n💡 Next steps:")
        print("   - Integrate the trained model into your chess engine")
        print("   - Test the model's performance on chess positions")
        print("   - Generate more training data for better results")

        return True

    def show_menu(self):
        """Display interactive menu for PGN training options."""
        print("\n" + "="*60)
        print("🎯 Chess Engine PGN Training System")
        print("   Based on ChessMood and Towards Data Science methodologies")
        print("="*60)
        print("1. Generate Synthetic Games")
        print("2. Generate Opening Database")
        print("3. Process PGN to Training Data")
        print("4. Train Neural Network")
        print("5. Run Full Pipeline (All Steps)")
        print("6. Show Training Statistics")
        print("7. Exit")
        print("="*60)

    def interactive_mode(self):
        """Run interactive menu system."""
        while True:
            self.show_menu()
            try:
                choice = input("Enter your choice (1-7): ").strip()

                if choice == '1':
                    num_games = int(input("Number of games to generate (default 100): ") or "100")
                    skill_levels = input("Skill levels (comma-separated, default: beginner,intermediate,advanced): ")
                    if not skill_levels:
                        skill_levels = "beginner,intermediate,advanced"
                    skill_list = [s.strip() for s in skill_levels.split(',')]
                    self.generate_synthetic_games(num_games, skill_list)

                elif choice == '2':
                    self.generate_opening_database()

                elif choice == '3':
                    pgn_input = input("PGN files (comma-separated or 'all' for all in pgn_training): ")
                    if pgn_input.lower() == 'all':
                        pgn_files = list(self.pgn_dir.glob("*.pgn"))
                    else:
                        pgn_files = [Path(f.strip()) for f in pgn_input.split(',')]
                    max_pos = int(input("Max positions (default 50000): ") or "50000")
                    self.process_pgn_to_training_data(pgn_files, max_positions=max_pos)

                elif choice == '4':
                    data_path = input("Training data path: ")
                    if not data_path:
                        # Find latest training data
                        data_files = list((self.data_dir / "training").glob("*.npz"))
                        if data_files:
                            data_path = str(max(data_files, key=lambda x: x.stat().st_mtime))
                        else:
                            print("❌ No training data found")
                            continue
                    epochs = int(input("Training epochs (default 50): ") or "50")
                    batch_size = int(input("Batch size (default 32): ") or "32")
                    self.train_neural_network(Path(data_path), epochs, batch_size)

                elif choice == '5':
                    num_games = int(input("Number of games (default 1000): ") or "1000")
                    epochs = int(input("Training epochs (default 50): ") or "50")
                    max_pos = int(input("Max positions (default 100000): ") or "100000")
                    self.run_full_pipeline(num_games, epochs, max_pos)

                elif choice == '6':
                    self.show_training_statistics()

                elif choice == '7':
                    print("👋 Goodbye!")
                    break

                else:
                    print("❌ Invalid choice. Please try again.")

            except ValueError as e:
                print(f"❌ Invalid input: {e}")
            except KeyboardInterrupt:
                print("\n👋 Goodbye!")
                break
            except Exception as e:
                print(f"❌ Error: {e}")

            input("\nPress Enter to continue...")

    def show_training_statistics(self):
        """Show statistics about training data and models."""
        print("\n📊 Training Statistics")
        print("="*40)

        # PGN files
        pgn_files = list(self.pgn_dir.glob("*.pgn"))
        print(f"📁 PGN Files: {len(pgn_files)}")
        for pgn_file in pgn_files:
            size_mb = pgn_file.stat().st_size / (1024 * 1024)
            print(".1f"
        # Training data
        training_dir = self.data_dir / "training"
        training_dir.mkdir(exist_ok=True)
        data_files = list(training_dir.glob("*.npz"))
        print(f"\n📊 Training Data Files: {len(data_files)}")
        for data_file in data_files:
            size_mb = data_file.stat().st_size / (1024 * 1024)
            print(".1f"
        # Models
        model_files = list(self.models_dir.glob("*.pt"))
        print(f"\n🤖 Trained Models: {len(model_files)}")
        for model_file in model_files:
            size_mb = model_file.stat().st_size / (1024 * 1024)
            print(".1f"


def main():
    """Main function for PGN training launcher."""
    parser = argparse.ArgumentParser(
        description="PGN Training Launcher for Chess Engine",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Run interactive menu
  python pgn_training_launcher.py

  # Generate synthetic games only
  python pgn_training_launcher.py --generate-games 500

  # Run full pipeline
  python pgn_training_launcher.py --full-pipeline --games 2000 --epochs 100

  # Process existing PGN files
  python pgn_training_launcher.py --process-pgn data/my_games.pgn
        """
    )

    parser.add_argument('--generate-games', type=int,
                       help='Generate N synthetic games')
    parser.add_argument('--generate-openings', action='store_true',
                       help='Generate opening database')
    parser.add_argument('--process-pgn', nargs='+',
                       help='Process PGN files to training data')
    parser.add_argument('--train-model', type=str,
                       help='Train model with specified training data')
    parser.add_argument('--full-pipeline', action='store_true',
                       help='Run complete pipeline')
    parser.add_argument('--games', type=int, default=1000,
                       help='Number of games for full pipeline')
    parser.add_argument('--epochs', type=int, default=50,
                       help='Training epochs for full pipeline')
    parser.add_argument('--max-positions', type=int, default=100000,
                       help='Max positions for full pipeline')
    parser.add_argument('--interactive', action='store_true',
                       help='Run interactive menu (default if no args)')

    args = parser.parse_args()

    launcher = PGNTrainingLauncher()

    # Check if any specific command was given
    has_command = any([
        args.generate_games, args.generate_openings, args.process_pgn,
        args.train_model, args.full_pipeline
    ])

    if not has_command or args.interactive:
        # Run interactive mode
        launcher.interactive_mode()
    else:
        # Run specific commands
        success = True

        if args.generate_games:
            result = launcher.generate_synthetic_games(args.generate_games)
            success &= (result is not None)

        if args.generate_openings:
            result = launcher.generate_opening_database()
            success &= (result is not None)

        if args.process_pgn:
            pgn_files = [Path(p) for p in args.process_pgn]
            result = launcher.process_pgn_to_training_data(pgn_files)
            success &= (result is not None)

        if args.train_model:
            result = launcher.train_neural_network(Path(args.train_model))
            success &= (result is not None)

        if args.full_pipeline:
            success &= launcher.run_full_pipeline(
                args.games, args.epochs, args.max_positions
            )

        if success:
            print("\n✅ All operations completed successfully!")
        else:
            print("\n❌ Some operations failed. Check the output above for details.")
            sys.exit(1)


if __name__ == "__main__":
    main()
