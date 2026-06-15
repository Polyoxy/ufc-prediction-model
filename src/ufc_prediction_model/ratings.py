"""
Age decay, recent form weighting, and durability calibration.
Core functions for realistic fighter strength estimation.
"""

from dataclasses import dataclass


@dataclass
class AgeDecayConfig:
    """Age-based performance decay configuration."""
    peak_age: int = 30
    decline_start: int = 33
    max_decline_rate: float = 0.025  # 2.5% per year after decline_start


def age_decay_multiplier(age: int, config: AgeDecayConfig | None = None) -> float:
    """
    Compute age decay multiplier using realistic decline curve.
    
    Peak at peak_age, linear decline after decline_start.
    
    Args:
        age: Fighter's current age
        config: AgeDecayConfig with parameters
    
    Returns:
        Multiplier [0.70, 1.0] applied to durability and output ratings
    """
    if config is None:
        config = AgeDecayConfig()
    
    if age <= config.peak_age:
        return 1.0
    
    if age < config.decline_start:
        # Gradual transition from peak to decline
        progress = (age - config.peak_age) / (config.decline_start - config.peak_age)
        return 1.0 - (progress * 0.05)  # 5% max drop before steep decline
    
    # Linear decline after decline_start
    years_past = age - config.decline_start
    decline = years_past * config.max_decline_rate
    return max(0.70, 1.0 - decline)


def compute_recent_form_momentum(
    last_5_results: list[dict] | None,
) -> float:
    """
    Compute momentum multiplier from last 3 fights.
    Win streak = boost, loss/layoff = penalty.
    
    Args:
        last_5_results: List of recent fights, each with 'result' ('W' or 'L')
    
    Returns:
        Momentum multiplier [0.80, 1.20] centered at 1.0
    """
    if not last_5_results or len(last_5_results) == 0:
        return 1.0
    
    # Weight recent fights more heavily
    weights = [0.50, 0.30, 0.20]  # Last 3 fights
    weighted_score = 0.0
    total_weight = 0.0
    
    for idx, fight in enumerate(last_5_results[:3]):
        if idx >= len(weights):
            break
        weight = weights[idx]
        result_score = 1.0 if fight.get("result") == "W" else 0.0
        weighted_score += result_score * weight
        total_weight += weight
    
    if total_weight == 0:
        return 1.0
    
    # Map [0, 1] -> [0.80, 1.20]
    normalized = weighted_score / total_weight
    return 0.80 + (normalized * 0.40)


def chin_durability_adjusted(
    age: int,
    ko_losses: int,
    total_fights: int,
    base_durability: float,
) -> float:
    """
    Adjust durability for age and knockout loss history.
    
    Args:
        age: Fighter's current age
        ko_losses: Losses by KO/TKO
        total_fights: Total career fights
        base_durability: Raw durability score (0-100)
    
    Returns:
        Adjusted durability (0-100)
    """
    age_mult = age_decay_multiplier(age)
    
    # KO loss penalty: each KO loss reduces durability
    ko_loss_rate = ko_losses / max(total_fights, 1)
    ko_penalty = ko_loss_rate * 20  # Up to 20-point penalty
    
    adjusted = base_durability * age_mult - ko_penalty
    return max(20.0, min(100.0, adjusted))
