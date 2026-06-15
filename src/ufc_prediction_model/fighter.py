"""Fighter data model and rating computations."""

from dataclasses import dataclass
from .ratings import age_decay_multiplier, compute_recent_form_momentum, chin_durability_adjusted


@dataclass
class Fighter:
    """UFC Fighter with computed ratings."""

    name: str
    age: int
    
    # Career record
    wins: int
    losses: int
    draws: int = 0
    ko_wins: int = 0
    
    # Career stats
    slpm: float = 0.0  # Strikes landed per minute
    str_def_pct: float = 50.0  # Striking defense %
    ko_rate_pct: float = 0.0  # KO win rate %
    
    # Dimension scores (0-100)
    striking: float = 50.0
    wrestling: float = 50.0
    cardio: float = 50.0
    durability: float = 50.0
    
    # Recent fights
    last_5_fights: list[dict] | None = None
    
    @property
    def total_fights(self) -> int:
        return self.wins + self.losses + self.draws
    
    @property
    def win_pct(self) -> float:
        """Raw win percentage."""
        if self.total_fights == 0:
            return 0.0
        return (self.wins / self.total_fights) * 100.0
    
    @property
    def age_multiplier(self) -> float:
        """Age-decay applied to all ratings."""
        return age_decay_multiplier(self.age)
    
    @property
    def momentum_multiplier(self) -> float:
        """Recent-form momentum multiplier."""
        return compute_recent_form_momentum(self.last_5_fights or [])
    
    @property
    def durability_adjusted(self) -> float:
        """Durability after age and KO loss penalties."""
        return chin_durability_adjusted(
            self.age,
            self.ko_wins - (self.wins - self.ko_wins),  # Rough KO loss estimate
            self.total_fights,
            self.durability,
        )
    
    @property
    def composite_rating(self) -> float:
        """Overall fighter strength (0-100)."""
        # Weight dimensions: striking 35%, wrestling 20%, cardio 25%, durability 20%
        base = (
            self.striking * 0.35
            + self.wrestling * 0.20
            + self.cardio * 0.25
            + self.durability_adjusted * 0.20
        )
        
        # Apply age decay and momentum
        adjusted = base * self.age_multiplier * self.momentum_multiplier
        return min(100.0, max(0.0, adjusted))
    
    def __repr__(self) -> str:
        return f"Fighter({self.name}, age={self.age}, record={self.wins}-{self.losses}, rating={self.composite_rating:.1f})"
