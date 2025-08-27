import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error
from sklearn.gaussian_process import GaussianProcessRegressor
from sklearn.gaussian_process.kernels import RBF, WhiteKernel

# Generate data
np.random.seed(0)
n = 100
X = np.random.rand(n, 1)
epsilon = 0.1 * np.random.randn(n, 1)
Y = X + epsilon

# Linear Regression: conditional expectation in linear function space
lin_model = LinearRegression()
lin_model.fit(X, Y)
Y_lin_pred = lin_model.predict(X)
mse_lin = mean_squared_error(Y, Y_lin_pred)

# Gaussian Process Regression: conditional expectation under GP prior
kernel = RBF(length_scale=0.2) + WhiteKernel(noise_level=0.01)
gpr_model = GaussianProcessRegressor(kernel=kernel)
gpr_model.fit(X, Y)
Y_gpr_pred, std = gpr_model.predict(X, return_std=True)
mse_gpr = mean_squared_error(Y, Y_gpr_pred)

# Output errors
print(f"Linear Projection MSE: {mse_lin:.4f}")
print(f"GPR Projection MSE:    {mse_gpr:.4f}")

# Plot results
plt.figure(figsize=(10, 6))
plt.scatter(X, Y, color='gray', alpha=0.5, label='Observed Y')
plt.plot(X, Y_lin_pred, color='red', label='Linear E[Y|X]')
plt.plot(X, Y_gpr_pred, color='blue', label='GPR E[Y|X]')
plt.fill_between(X.ravel(), Y_gpr_pred.ravel() - 2*std, Y_gpr_pred.ravel() + 2*std, 
                 color='blue', alpha=0.2, label='GPR ±2σ')
plt.title("Conditional Expectation: Linear vs Gaussian Process Regression")
plt.xlabel("X")
plt.ylabel("Y")
plt.legend()
plt.grid(True)
plt.show()
