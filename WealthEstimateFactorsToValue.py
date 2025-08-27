import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Define a toy factor model
# Let's say we have 3 assets and 2 factors (e.g., momentum and value)

np.random.seed(0)

# Simulated factor returns over 100 days
T = 100
factors = np.random.normal(0, 0.01, size=(T, 2))  # 2 factors

# Betas of each asset to each factor
betas = np.array([
    [0.5, -0.2],  # Asset 1: positive momentum, negative value
    [0.1,  0.4],  # Asset 2: mild momentum, strong value
    [-0.3, 0.1],  # Asset 3: anti-momentum, mild value
])

# Expected returns from factor model
expected_returns = factors @ betas.T  # shape (T, 3)

# Define a simple utility-based allocation function
def optimal_portfolio(factor_obs, betas, risk_aversion=5.0):
    """
    Given current factor observation, compute optimal weights for 3 assets
    using mean-variance optimization with quadratic utility.
    """
    mu = factor_obs @ betas.T  # expected returns
    cov = np.eye(len(mu)) * 0.002  # assume small, equal risk
    inv_cov = np.linalg.inv(cov)
    weights = inv_cov @ mu / (risk_aversion)
    return weights / weights.sum()  # normalize weights

# Apply this daily
weights_over_time = np.array([
    optimal_portfolio(factors[t], betas) for t in range(T)
])

# Simulate wealth trajectory
initial_wealth = 1.0
wealth = [initial_wealth]
for t in range(T):
    r = expected_returns[t]
    w = weights_over_time[t]
    next_wealth = wealth[-1] * (1 + w @ r)
    wealth.append(next_wealth)

# Convert to DataFrame for plotting
wealth_df = pd.DataFrame({
    'Day': range(T + 1),
    'Wealth': wealth
})

import ace_tools as tools; tools.display_dataframe_to_user(name="Wealth and Portfolio Trajectory", dataframe=wealth_df)
