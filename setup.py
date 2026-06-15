from setuptools import setup, find_packages

setup(
    name="ufc-prediction-model",
    version="0.1.0",
    description="Transparent, community-driven UFC fight outcome modeling with Bayesian calibration",
    author="UFC Prediction Model Contributors",
    license="MIT",
    python_requires=">=3.10",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    install_requires=[
        "numpy>=1.24.0",
        "pandas>=2.0.0",
        "scipy>=1.10.0",
        "pydantic>=2.0.0",
        "matplotlib>=3.7.0",
    ],
    extras_require={
        "dev": [
            "pytest>=7.4.0",
            "pytest-cov>=4.1.0",
            "black>=23.0.0",
            "ruff>=0.1.0",
            "mypy>=1.5.0",
        ],
    },
    project_urls={
        "Repository": "https://github.com/Polyoxy/ufc-prediction-model",
        "Issues": "https://github.com/Polyoxy/ufc-prediction-model/issues",
    },
)
