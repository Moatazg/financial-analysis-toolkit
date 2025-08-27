import numpy as np
import matplotlib.pyplot as plt

# Step 1: Define the quadratic generator phi and its gradient
def phi(x):
    return 0.5 * np.dot(x, x)  # φ(x) = 1/2 * ||x||^2

def grad_phi(x):
    return x  # ∇φ(x) = x (Euclidean case)

# Step 2: Generate synthetic linear data
np.random.seed(42)
N = 50
x = np.linspace(0, 10, N)
X = np.vstack([np.ones(N), x]).T  # Design matrix: intercept and slope
true_beta = np.array([2.0, 0.5])
y = X @ true_beta + np.random.normal(scale=1.0, size=N)

# Step 3: Projection with quadratic Bregman divergence
XtX = X.T @ X
Xty = X.T @ y
beta_hat = np.linalg.solve(XtX, Xty)  # Normal equations solution
y_hat = X @ beta_hat
residual = y - y_hat

# Step 4: Verify variational inequality: ⟨∇φ(y) - ∇φ(ŷ), z - ŷ⟩ ≤ 0 for all z in the model space
# Pick a random z in the model space: z = X @ beta_z
beta_z = beta_hat + np.random.randn(2) * 0.5
z = X @ beta_z

inner_product = np.dot(grad_phi(y) - grad_phi(y_hat), z - y_hat)

# Step 5: Add a second example using KL divergence
def phi_kl(p):
    return np.sum(p * np.log(p))  # generator for KL divergence

def grad_phi_kl(p):
    return np.log(p) + 1  # gradient of negative entropy

# For KL, use positive data
p = np.abs(np.random.rand(N)) + 1e-2
q = np.abs(np.random.rand(N)) + 1e-2
grad_diff_kl = grad_phi_kl(p) - grad_phi_kl(q)
v_kl = p - q
inner_product_kl = np.dot(grad_diff_kl, v_kl)

import pandas as pd
import ace_tools as tools

df = pd.DataFrame({
    "Condition": ["Quadratic case", "KL divergence case"],
    "Inner product ⟨∇φ(x)-∇φ(ŷ), z-ŷ⟩": [inner_product, inner_product_kl],
    "Expected sign": ["≤ 0", "≥ 0 (since z=ŷ minimizes divergence)"]
})
tools.display_dataframe_to_user(name="Bregman Divergence Projection Conditions", dataframe=df)
