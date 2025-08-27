# Interpolation and Financial Modeling

This repository explores the intersection of **mathematical interpolation**, **variational optimization**, and **financial modeling**. 
It includes implementations of Bregman divergences, conditional expectations, dynamic programming, and Euler–Lagrange/Lagrangian connections, alongside practical applications in portfolio optimization and **Tadawul** (Saudi Exchange) data collection.

## Features

- **Mathematical Foundations**
  - Variational methods with **Bregman divergences**
  - Conditional expectations & evaluation functionals
  - Dynamic Programming vs. Euler–Lagrange / Lagrangian approaches
  - Hybrid and polynomial interpolation methods

- **Financial Applications**
  - **Merton** portfolio optimization model
  - **MDP for stocks** (control-theoretic trading)
  - Momentum/technical indicators (`momentum_indicators*.py`)
  - Wealth estimation & example plots (`wealth_paths.png`)

- **Data Collection**
  - Automated Selenium scrapers for **Tadawul** (`TadawulScraping*.py`, `SeleniumTadawul.py`)
  - Helpers for stock data prep & generation (`StockDataGeneration.py`, `tadawul.py`)

## Repository Layout (cleaned)

This repo was cleaned to focus on core research and practical code. **Assignments/utilities** were removed, and any **embedded virtual environment** was excluded (use `requirements.txt` instead).

- Core math & optimization: `BregmanDivergence-VariationalNormalEquations.sty`, `ConditionalExpectation*.py/.sty`, `DP*.py/.sty`, `ELvsDP.py`, `NormalEquations-VariationalMethod.py`, `HybridPolynomials.py`, `DifferentPolynomials.py`, `InducingDynamics.sty`
- Finance models: `Merton.py`, `MDPforStocks.py`, `WealthEstimateFactorsToValue.py`, `momentum_indicators*.py`, `wealth_paths.png`
- Data collection: `TadawulScraping*.py`, `SeleniumTadawul.py`, `StockDataGeneration.py`, `tadawul.py`
- Misc: `12Data.py` (data utilities), `README.md`, `requirements.txt`

## Quickstart

### 1) Environment
```bash
python -m venv .venv
# Linux/Mac:
source .venv/bin/activate
# Windows:
# .venv\Scripts\activate

pip install -r requirements.txt
```

> Note: The original repo bundled a local virtual environment folder. This cleaned repo uses a standard, portable `requirements.txt` instead.

### 2) Examples

**Run portfolio & trading models**
```bash
python Merton.py
python MDPforStocks.py
```

**Scrape Tadawul data (headless recommended)**
```bash
python TadawulScraping.py
```
> You'll need a compatible **Chrome/Chromium + chromedriver** or a Selenium manager setup for your OS.

**Explore interpolation & variational scripts**
```bash
python HybridPolynomials.py
python DifferentPolynomials.py
python NormalEquations-VariationalMethod.py
```

## Requirements

Python 3.8+ and the packages listed in `requirements.txt`. You may need system-level drivers/binaries for Selenium (e.g., Chrome + chromedriver).

## License & Disclaimer

This code is provided for **research and educational** purposes. Some scripts interact with third‑party websites; ensure you comply with their terms and local laws. Review individual files for specific usage rights.
