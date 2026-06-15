# Contributing to UFC Prediction Model

Thank you for your interest in improving this project. We welcome contributions from the community.

## Ways to Contribute

### 1. Fighter Data Updates

Keep fighter records current with verified information:

- Recent fight results (wins/losses, methods, round finishes)
- Retirement/return status
- Training camp changes
- Physical condition (injuries, weight movements)

**How to submit:**

1. Fork the repository
2. Create a branch: `git checkout -b update/fighter_data_june_2024`
3. Edit `data/fighters.csv` with verified information
4. Include sources (UFC.com, official announcements, credible MMA media)
5. Open a Pull Request with:
   - Fighter names updated
   - Data sources linked
   - Verification date

### 2. Matchup Adjustment Proposals

Propose refinements when you see a model edge or blind spot:

**How to propose:**

1. Open an issue with label `adjustment-proposal`
2. Fill out the template:

```markdown
## Fighter Matchup: [Fighter A] vs [Fighter B]

### Current Model Probability
- Fighter A: 60%
- Fighter B: 40%

### Proposed Adjustment
- Fighter A: +5% (to 65%)

### Reasoning
- Specific edge: [One clear reason]
- Evidence: [Link to tape, precedent, or expert commentary]
- Confidence: High / Medium / Low

### Submitted by
@your_username
```

3. Maintainers will review and test
4. If approved, added to `data/human_adjustments.json`

### 3. Bug Reports

Found a calculation error or visualization issue?

1. Open an issue with label `bug`
2. Include:
   - What you expected
   - What actually happened
   - Steps to reproduce
   - Your Python/OS versions

### 4. Model Improvements

Have an idea to improve accuracy or add a new feature?

1. Open an issue with label `enhancement`
2. Describe the improvement and why
3. Discuss before coding (save effort if it's out of scope)
4. Submit PR with tests

## Development Setup

```bash
git clone https://github.com/Polyoxy/ufc-prediction-model.git
cd ufc-prediction-model
python -m venv venv
source venv/bin/activate  # or `venv\Scripts\activate` on Windows
pip install -r requirements.txt
pip install -r requirements-dev.txt
```

## Testing

Run the test suite before submitting:

```bash
pytest tests/ -v --cov=src
```

## Code Style

- Follow PEP 8
- Use type hints for functions
- Add docstrings to all modules/classes/functions
- Black formatting: `black src/ tests/`

## Pull Request Process

1. Update `CHANGELOG.md` with your changes
2. Ensure all tests pass
3. Write a clear PR description
4. Reference any related issues
5. Wait for maintainer review

## Questions?

Open a discussion or issue. We're here to help.

---

**Code of Conduct**: Be respectful. Disagreements are fine; personal attacks are not.
