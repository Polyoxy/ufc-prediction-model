"""
Monte Carlo simulation engine for UFC fight outcome prediction.
"""

import numpy as np
from dataclasses import dataclass
from .fighter import Fighter


@dataclass
class FightOutcome:
    """Single simulation outcome."""
    fighter1_wins: bool
    finish_round: int | None  # Round where finish occurred, None if decision
    method: str  # "KO/TKO", "Submission", "Decision"


class SimulationEngine:
    """Run Monte Carlo simulations for UFC fights."""

    def __init__(self, n_simulations: int = 10000, seed: int | None = None):
        """
        Initialize simulation engine.
        Args:
            n_simulations: Number of Monte Carlo iterations per fight
            seed: Random seed for reproducibility
        """
        self.n_sims = n_simulations
        if seed is not None:
            np.random.seed(seed)
    
    def predict_fight(
        self,
        fighter1: Fighter,
        fighter2: Fighter,
    ) -> dict:
        """
        Simulate a fight and return probabilities.
        
        Args:
            fighter1, fighter2: Fighter objects
        
        Returns:
            Dict with win%, finish rate, method split
        """
        outcomes = []
        
        for _ in range(self.n_sims):
            # Simulate based on composite ratings + finish probability
            fighter1_rating = fighter1.composite_rating
            fighter2_rating = fighter2.composite_rating
            
            # Normalize to win probabilities
            total_rating = fighter1_rating + fighter2_rating
            if total_rating == 0:
                fighter1_win_pct = 50.0
            else:
                fighter1_win_pct = (fighter1_rating / total_rating) * 100.0
            
            # Determine winner
            fighter1_wins = np.random.random() < (fighter1_win_pct / 100.0)
            
            # Simulate finish (rough estimation)
            # Higher striking + lower durability opponent = higher finish chance
            avg_striking = (fighter1.striking + fighter2.striking) / 2
            finish_chance = (avg_striking / 100.0) * 0.7  # Up to 70% finish rate
            
            if np.random.random() < finish_chance:
                # Determine round
                finish_round = np.random.choice([1, 2, 3, 4, 5], p=[0.3, 0.25, 0.2, 0.15, 0.1])
                method = np.random.choice(["KO/TKO", "Submission"], p=[0.7, 0.3])
            else:
                finish_round = None
                method = "Decision"
            
            outcomes.append(FightOutcome(fighter1_wins, finish_round, method))
        
        # Calculate probabilities
        fighter1_wins = sum(1 for o in outcomes if o.fighter1_wins) / len(outcomes) * 100.0
        
        # Finish rates
        finishes = [o for o in outcomes if o.finish_round is not None]
        finish_rate = len(finishes) / len(outcomes) * 100.0
        
        # Method split
        ko_rate = sum(1 for o in outcomes if o.method == "KO/TKO") / len(outcomes) * 100.0
        sub_rate = sum(1 for o in outcomes if o.method == "Submission") / len(outcomes) * 100.0
        dec_rate = 100.0 - ko_rate - sub_rate
        
        return {
            "fighter1_name": fighter1.name,
            "fighter2_name": fighter2.name,
            "fighter1_win_pct": fighter1_win_pct,
            "fighter2_win_pct": 100.0 - fighter1_win_pct,
            "finish_rate": finish_rate,
            "ko_rate": ko_rate,
            "sub_rate": sub_rate,
            "dec_rate": dec_rate,
        }
    
    def predict_card(self, fights: list[tuple[Fighter, Fighter]]) -> list[dict]:
        """
        Predict multiple fights on a card.
        
        Args:
            fights: List of (fighter1, fighter2) tuples
        
        Returns:
            List of prediction dicts
        """
        return [self.predict_fight(f1, f2) for f1, f2 in fights]
