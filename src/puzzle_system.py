"""Built-in tactical puzzles inspired by online puzzle trainers."""
from __future__ import annotations

from dataclasses import dataclass
from typing import List
import random


@dataclass(frozen=True)
class ChessPuzzle:
    puzzle_id: str
    fen: str
    theme: str
    prompt: str
    solution_uci: List[str]


DEFAULT_PUZZLES = [
    ChessPuzzle(
        puzzle_id="mate_in_1_001",
        fen="6k1/5ppp/8/8/8/8/5PPP/6KQ w - - 0 1",
        theme="mate",
        prompt="White to move and mate in 1.",
        solution_uci=["h1h7"],
    ),
    ChessPuzzle(
        puzzle_id="fork_001",
        fen="r1bqkbnr/pppp1ppp/2n5/4p3/2B1P3/5N2/PPPP1PPP/RNBQK2R w KQkq - 0 1",
        theme="fork",
        prompt="White to move and win material with a tactical fork.",
        solution_uci=["c4f7"],
    ),
]


class PuzzleTrainer:
    def __init__(self, puzzles: List[ChessPuzzle] | None = None) -> None:
        self.puzzles = puzzles or DEFAULT_PUZZLES

    def get_random_puzzle(self, theme: str | None = None) -> ChessPuzzle:
        pool = [p for p in self.puzzles if theme is None or p.theme == theme]
        if not pool:
            raise ValueError(f"No puzzles found for theme: {theme}")
        return random.choice(pool)

    def check_solution(self, puzzle: ChessPuzzle, moves_uci: List[str]) -> bool:
        return moves_uci == puzzle.solution_uci
