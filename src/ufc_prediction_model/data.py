"""Data loading and parsing utilities."""

import csv
import json
from pathlib import Path
from .fighter import Fighter


def load_fighters(csv_path: str | Path) -> dict[str, Fighter]:
    """
    Load fighters from CSV.
    
    Expected columns: name, age, wins, losses, draws, ko_wins, 
                      slpm, str_def_pct, ko_rate_pct, 
                      striking, wrestling, cardio, durability
    
    Args:
        csv_path: Path to fighters CSV
    
    Returns:
        Dict mapping fighter names to Fighter objects
    """
    fighters = {}
    
    try:
        with open(csv_path, "r") as f:
            reader = csv.DictReader(f)
            for row in reader:
                fighter = Fighter(
                    name=row["name"],
                    age=int(row.get("age", 30)),
                    wins=int(row.get("wins", 0)),
                    losses=int(row.get("losses", 0)),
                    draws=int(row.get("draws", 0)),
                    ko_wins=int(row.get("ko_wins", 0)),
                    slpm=float(row.get("slpm", 0.0)),
                    str_def_pct=float(row.get("str_def_pct", 50.0)),
                    ko_rate_pct=float(row.get("ko_rate_pct", 0.0)),
                    striking=float(row.get("striking", 50.0)),
                    wrestling=float(row.get("wrestling", 50.0)),
                    cardio=float(row.get("cardio", 50.0)),
                    durability=float(row.get("durability", 50.0)),
                )
                fighters[fighter.name.lower()] = fighter
    except FileNotFoundError:
        print(f"Warning: Fighters file {csv_path} not found")
    
    return fighters


def load_adjustments(json_path: str | Path) -> dict:
    """
    Load human adjustments from JSON.
    
    Args:
        json_path: Path to adjustments JSON
    
    Returns:
        Dict of adjustments by fight_fighter key
    """
    try:
        with open(json_path, "r") as f:
            data = json.load(f)
        return data
    except FileNotFoundError:
        print(f"Warning: Adjustments file {json_path} not found")
        return {}
