# UFC Fight Prediction Model

> A transparent, community-driven framework for UFC fight outcome modeling with Bayesian shrinkage, age-decay calibration, and publication-quality visualizations.

![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue)
![License: MIT](https://img.shields.io/badge/license-MIT-green)

## 🥊 What This Does

Builds **probabilistic fight outcome models** for UFC matchups by combining:

- **Win probability estimates** from historical fighter records (Bayesian shrinkage)
- **Age-decay modeling** for durability decline post-30
- **Recent-form weighting** (last 3 fights 1.5x heavier than career average)
- **Finish rate analysis** (KO/TKO, submission, decision splits)
- **Human expertise integration** via collaborative adjustments
- **Market calibration** against DraftKings implied probabilities
- **Publication-quality dashboards** showing edges and method-of-victory splits

## 🎯 The Philosophy

The model starts with **UFC Stats** (raw records, strike metrics, takedown rates), applies **Bayesian shrinkage** to reduce noise from small sample sizes, then layers in **real-world durability factors** (age decay, accumulated damage, recent form) that the statistics alone can't capture.

A human analyst (you, your buddy, anyone sharp) can then flag **specific matchup dynamics** the data missed — cardio advantages, style clashes, training camp signals — and propose adjustments. The model logs these, tracks their hit rate over time, and gets smarter with every card.

## 📖 Origins: The Gaethje Case

In 2023, this approach nailed **Gaethje vs. Holloway** by recognizing that while Holloway's 19-UFC-win record *looked* dominant, his age (35), recovery demands, and Gaethje's specific style advantages created an edge the market underpriced. Gaethje won decisively.

The goal: systematize that insight. Make it transparent, repeatable, and collaborative.

## 🚀 Quick Start

### Installation

```bash
git clone https://github.com/Polyoxy/ufc-prediction-model.git
cd ufc-prediction-model
pip install -r requirements.txt
```

### Run a Sample Card

```python
from src.engine import SimulationEngine
from src.data import load_fighters, load_adjustments
from src.visualization import UFCDashboard

# Load fighter data and adjustments
fighters = load_fighters("data/fighters.csv")
adjustments = load_adjustments("data/human_adjustments.json")

# Create engine and run card
engine = SimulationEngine(fighters, adjustments)
card = engine.predict_card([
    ("Justin Gaethje", "Max Holloway"),
    ("Ilia Topuria", "Volkanovski"),
])

# Visualize
dashboard = UFCDashboard()
fig, timestamp = dashboard.generate(
    card,
    card_name="UFC 300 Analysis",
    output_path="output.png"
)
```

See `/examples` for a full walkthrough.

## 📊 Key Features

- **Reproducible**: All inputs logged, all calculations traceable
- **Community-Driven**: Submit fighter updates, propose matchup adjustments
- **Transparent**: See exactly how the model weights age, form, and stats
- **Calibrated**: Validate against historical outcomes
- **Zero Betting API Dependency**: Run entirely offline
- **Publication-Ready Visuals**: High-DPI multi-panel dashboards

## 🔬 Model Components

### Base Win Probability
`win_pct = wins / total_fights` (shrunk toward weight-class prior)

### Age Decay
Durability decays ~2.5% per year after age 30:
```
durability_adjusted = base_durability × (0.975 ^ (age - 30))
```

### Recent Form Momentum
Last 3 fights weighted 1.5x heavier than career average. Win streak = up to +15%, loss/injury = −20%.

### Finish Rate
Splits across KO/TKO, submission, decision based on striking output, takedown defense, wrestling efficiency.

### Human Adjustments
Logged overrides for:
- **Specific matchup edges** ("Fighter A's wrestling shuts down Fighter B")
- **Injury/Training camp signals** ("New striking coach changes dynamic")
- **Rule/Sample size concerns** ("Debuting fighter, regress toward mean")

## 📈 Dashboard Panels

1. **Card Probabilities** — Win % for each fight (adjusted)
2. **Market Edge** — Model % vs. DraftKings implied %
3. **Finish Rates** — KO/TKO vs. submission vs. decision %
4. **Durability Penalty** — Age-decay visualization
5. **Momentum Effect** — Recent-form multipliers
6. **Method-of-Victory Split** — Outcome composition
7. **Adjustment Log** — All human tweaks with reasoning

## 📋 Data Format

### `data/fighters.csv`
```
fighter_name,ufc_wins,ufc_losses,ko_rate,age,injury_status,...
Justin Gaethje,18,4,0.50,35,healthy
```

### `data/human_adjustments.json`
```json
{
  "gaethje_vs_topuria": {
    "fighter": "gaethje",
    "adjustment_pct": 8.5,
    "reason": "Age/mileage not weighted enough. Elite cardio holds up.",
    "confidence": "high",
    "tags": ["age", "cardio", "durability"],
    "timestamp": "2024-06-14T22:30:00Z"
  }
}
```

## 🤝 Contributing

We welcome:
- **Fighter data updates** (verified recent wins/losses)
- **Adjustment proposals** with detailed reasoning
- **Bug reports & model refinement suggestions**
- **Calibration analyses** (how well did we predict?)

See [CONTRIBUTING.md](CONTRIBUTING.md) for details.

## ⚠️ Disclaimer

**This is a research tool, not financial advice.** UFC outcomes are inherently uncertain. The model captures edges but cannot predict individual fights with certainty. Betting decisions require multiple data sources and personal risk assessment.

## 📄 License

MIT License — see [LICENSE](LICENSE) for details. Free to use, modify, and distribute.

## 🙏 Acknowledgments

- UFC, DraftKings for public data
- Combat sports analysts who shaped initial methodology
- Open-source community (matplotlib, pandas, numpy, scipy)

---

**Let's build this together.** 🥊

Questions? Open an issue. Idea? Submit a PR. Sharp read on a matchup? Propose an adjustment.
