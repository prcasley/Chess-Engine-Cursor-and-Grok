"""Simple adaptive player profiling for move-style inference."""
from __future__ import annotations

from dataclasses import dataclass, asdict
from pathlib import Path
import json
from typing import Dict


@dataclass
class PlayerProfile:
    games_observed: int = 0
    average_game_length: float = 0.0
    average_blunder_rate: float = 0.0
    aggressiveness: float = 0.0
    preferred_opening_family: str = "unknown"


class PlayerProfiler:
    """Tracks a lightweight profile for each player and updates it online."""

    def __init__(self, db_path: str = "data/player_profiles.json") -> None:
        self.db_path = Path(db_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._profiles: Dict[str, PlayerProfile] = {}
        self._load()

    def _load(self) -> None:
        if not self.db_path.exists():
            return
        raw = json.loads(self.db_path.read_text(encoding="utf-8"))
        self._profiles = {name: PlayerProfile(**vals) for name, vals in raw.items()}

    def _save(self) -> None:
        data = {name: asdict(profile) for name, profile in self._profiles.items()}
        self.db_path.write_text(json.dumps(data, indent=2), encoding="utf-8")

    def update_player(
        self,
        player_id: str,
        game_length: int,
        blunder_rate: float,
        aggressiveness: float,
        opening_family: str,
    ) -> PlayerProfile:
        profile = self._profiles.get(player_id, PlayerProfile())
        n = profile.games_observed
        profile.games_observed += 1
        profile.average_game_length = (profile.average_game_length * n + game_length) / (n + 1)
        profile.average_blunder_rate = (profile.average_blunder_rate * n + blunder_rate) / (n + 1)
        profile.aggressiveness = (profile.aggressiveness * n + aggressiveness) / (n + 1)
        if n == 0 or opening_family != "unknown":
            profile.preferred_opening_family = opening_family
        self._profiles[player_id] = profile
        self._save()
        return profile

    def get_player(self, player_id: str) -> PlayerProfile:
        return self._profiles.get(player_id, PlayerProfile())
