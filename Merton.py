import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Parameters
n_risky = 4    # Number of risky assets
m_safe = 2     # Number of safe assets
gamma = 3      # Risk aversion
T = 1.0        # Time horizon (in years)
N = 252        # Number of time steps
dt = T / N
n_sim = 5      # Number of simulation paths
X0 = 1.0       # Initial wealth

# Generate expected returns for risky assets
np.random.seed(42)
mu = np.random.uniform(0.06, 0.10, size=n_risky)

# Generate a random positive-definite covariance matrix
A = np.random.randn(n_risky, n_risky)
Sigma = A @ A.T  # Ensures positive-definiteness

# Generate risk-free rates for safe assets and pick the max as effective rate
r_safe = np.random.uniform(0.015, 0.025, size=m_safe)
r_eff = np.max(r_safe)

# Compute optimal risky asset allocation using generalized Merton formula
excess_returns = mu - r_eff
inv_Sigma = np.linalg.inv(Sigma)
pi_star = (1 / gamma) * inv_Sigma @ excess_returns

# Calculate safe asset allocation
safe_weight = 1.0 - np.sum(pi_star)
safe_allocation = (safe_weight / m_safe) * np.ones(m_safe)

# Store allocation results
alloc_labels = [f"Risky Asset {i+1}" for i in range(n_risky)] + [f"Safe Asset {j+1}" for j in range(m_safe)]
alloc_values = list(pi_star) + list(safe_allocation)
df_alloc = pd.DataFrame([alloc_values], columns=alloc_labels, index=["Optimal Allocation"])

print("=== Optimal Portfolio Allocation ===")
print(df_alloc.to_string())

# Simulate wealth evolution
L = np.linalg.cholesky(Sigma)
time = np.linspace(0, T, N+1)
wealth_paths = np.zeros((n_sim, N+1))
wealth_paths[:, 0] = X0

for sim in range(n_sim):
    X = X0
    for t in range(1, N+1):
        dW = np.random.randn(n_risky)
        dS_over_S = mu * dt + L @ (np.sqrt(dt) * dW)
        risky_return = pi_star @ dS_over_S
        safe_return = safe_weight * r_eff * dt
        dX = X * (risky_return + safe_return)
        X += dX
        wealth_paths[sim, t] = X

# Plot wealth paths
for i in range(n_sim):
    plt.plot(time, wealth_paths[i])
plt.title(f"Simulated Wealth Paths (n={n_risky} risky, m={m_safe} safe assets)")
plt.xlabel("Time (years)")
plt.ylabel("Wealth")
plt.grid(True)
plt.show()

