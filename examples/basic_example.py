"""
Basic example: Load fighters and run a single fight simulation.
"""

import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from ufc_prediction_model import Fighter, SimulationEngine
from ufc_prediction_model.adjustments import AdjustmentStore, apply_adjustment


def main():
    # Create fighters
    gaethje = Fighter(
        name="Justin Gaethje",
        age=37,
        wins=23,
        losses=3,
        ko_wins=8,
        slpm=6.71,
        str_def_pct=59.0,
        striking=82.0,
        wrestling=72.0,
        cardio=88.0,
        durability=78.0,
    )
    
    topuria = Fighter(
        name="Ilia Topuria",
        age=27,
        wins=14,
        losses=1,
        ko_wins=4,
        slpm=4.82,
        str_def_pct=61.0,
        striking=75.0,
        wrestling=45.0,
        cardio=85.0,
        durability=92.0,
    )
    
    # Simulate fight
    engine = SimulationEngine(n_simulations=10000, seed=42)
    prediction = engine.predict_fight(gaethje, topuria)
    
    print("=== UFC Fight Prediction ===\n")
    print(f"{prediction['fighter1_name']} vs {prediction['fighter2_name']}\n")
    print(f"Model Probabilities:")
    print(f"  {prediction['fighter1_name']}: {prediction['fighter1_win_pct']:.1f}%")
    print(f"  {prediction['fighter2_name']}: {prediction['fighter2_win_pct']:.1f}%\n")
    print(f"Finish Rate: {prediction['finish_rate']:.1f}%")
    print(f"  KO/TKO: {prediction['ko_rate']:.1f}%")
    print(f"  Submission: {prediction['sub_rate']:.1f}%")
    print(f"  Decision: {prediction['dec_rate']:.1f}%\n")
    
    # Apply human adjustment
    adjustment_store = AdjustmentStore("data/human_adjustments.json")
    adj = adjustment_store.get_adjustment("gaethje_vs_topuria", "gaethje")
    
    if adj:
        adjusted_prob = apply_adjustment(prediction['fighter1_win_pct'], adj.adjustment_pct)
        print(f"Human Adjustment Applied (+{adj.adjustment_pct}%)")
        print(f"  Reason: {adj.reason}")
        print(f"  Confidence: {adj.confidence}")
        print(f"  Adjusted Probability: {adjusted_prob:.1f}%\n")


if __name__ == "__main__":
    main()
