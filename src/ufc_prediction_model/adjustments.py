"""
Human adjustment system for collaborative fighter calibration.
Tracks expert intervention in fighter probability estimates.
"""

import json
from dataclasses import dataclass, asdict
from pathlib import Path
from datetime import datetime


@dataclass
class FighterAdjustment:
    """Single adjustment applied to a fighter prediction."""

    adjustment_id: str  # "gaethje_vs_topuria_gaethje"
    fight_name: str  # "gaethje_vs_topuria"
    fighter_name: str  # Fighter being adjusted
    adjustment_pct: float  # Win prob adjustment: -50 to +50
    reason: str  # Human-readable explanation
    confidence: str  # "low" | "medium" | "high"
    timestamp: str  # ISO 8601 datetime
    tags: list[str] | None = None  # ["age", "cardio", "matchup"]

    def __post_init__(self):
        if self.tags is None:
            self.tags = []
        if not -50 <= self.adjustment_pct <= 50:
            raise ValueError(f"adjustment_pct {self.adjustment_pct} out of range")
        if self.confidence not in ("low", "medium", "high"):
            raise ValueError("confidence must be low|medium|high")


class AdjustmentStore:
    """
    Simple JSON-based adjustment store.
    Easy to read, edit, and version control.
    """

    def __init__(self, store_path: Path | str = "data/human_adjustments.json"):
        """
        Initialize adjustment store.
        Args:
            store_path: Path to JSON file
        """
        self.store_path = Path(store_path)
        self.adjustments: dict[str, FighterAdjustment] = {}
        self._load()

    def _load(self) -> None:
        """Load adjustments from JSON file."""
        if not self.store_path.exists():
            return

        try:
            with open(self.store_path, "r") as f:
                data = json.load(f)
            for adj_id, adj_dict in data.items():
                self.adjustments[adj_id] = FighterAdjustment(**adj_dict)
        except Exception as e:
            print(f"Warning: Failed to load adjustments: {e}")

    def _save(self) -> None:
        """Persist adjustments to JSON file."""
        self.store_path.parent.mkdir(parents=True, exist_ok=True)
        with open(self.store_path, "w") as f:
            data = {adj_id: asdict(adj) for adj_id, adj in self.adjustments.items()}
            json.dump(data, f, indent=2)

    def add_adjustment(
        self,
        fight_name: str,
        fighter_name: str,
        adjustment_pct: float,
        reason: str,
        confidence: str = "medium",
        tags: list[str] | None = None,
    ) -> FighterAdjustment:
        """
        Add human adjustment.
        Args:
            fight_name: "gaethje_vs_topuria"
            fighter_name: Fighter being adjusted
            adjustment_pct: Win prob change (-50 to +50)
            reason: Explanation
            confidence: "low" | "medium" | "high"
            tags: Categories for filtering
        """
        if tags is None:
            tags = []

        adjustment_id = f"{fight_name}_{fighter_name}".lower()
        timestamp = datetime.now().isoformat()

        adj = FighterAdjustment(
            adjustment_id=adjustment_id,
            fight_name=fight_name,
            fighter_name=fighter_name,
            adjustment_pct=adjustment_pct,
            reason=reason,
            timestamp=timestamp,
            confidence=confidence,
            tags=tags,
        )

        self.adjustments[adjustment_id] = adj
        self._save()
        return adj

    def get_adjustment(self, fight_name: str, fighter_name: str) -> FighterAdjustment | None:
        """Retrieve adjustment for fighter in fight."""
        adjustment_id = f"{fight_name}_{fighter_name}".lower()
        return self.adjustments.get(adjustment_id)

    def list_all(self) -> list[FighterAdjustment]:
        """Return all adjustments sorted by timestamp (newest first)."""
        return sorted(self.adjustments.values(), key=lambda x: x.timestamp, reverse=True)


def apply_adjustment(base_win_pct: float, adjustment_pct: float) -> float:
    """Apply adjustment percentage to base win probability."""
    adjusted = base_win_pct + adjustment_pct
    return max(0.0, min(100.0, adjusted))
