import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.neighbors import KNeighborsRegressor

# Step 1: Simulate data
np.random.seed(42)
n_samples = 100
X = np.random.uniform(0, 10, size=(n_samples, 1))
Y = np.sin(X).ravel() + np.random.normal(scale=0.5, size=n_samples)

# Step 2: Fit models
# Linear regression (biased if model is misspecified)
lin_reg = LinearRegression()
lin_reg.fit(X, Y)
Y_pred_lin = lin_reg.predict(X)

# k-Nearest Neighbors (non-parametric estimate of E[Y|X])
knn = KNeighborsRegressor(n_neighbors=10)
knn.fit(X, Y)
Y_pred_knn = knn.predict(X)

# Step 3: Sort for plotting
X_plot = X.ravel()
sorted_idx = np.argsort(X_plot)
X_sorted = X_plot[sorted_idx]
Y_sorted = Y[sorted_idx]
Y_lin_sorted = Y_pred_lin[sorted_idx]
Y_knn_sorted = Y_pred_knn[sorted_idx]

# Step 4: Plot predictions
plt.figure(figsize=(10, 6))
plt.scatter(X, Y, label='Data', alpha=0.4)
plt.plot(X_sorted, Y_lin_sorted, label='Linear Regression (E[Y|X] approx)', color='red')
plt.plot(X_sorted, Y_knn_sorted, label='k-NN Regression (E[Y|X] approx)', color='green')
plt.title('Conditional Expectation Approximation')
plt.xlabel('X')
plt.ylabel('Y')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()

# Step 5: Compute squared errors
squared_error_lin = (Y - Y_pred_lin) ** 2
squared_error_knn = (Y - Y_pred_knn) ** 2

# Step 6: Sort squared errors for plotting
sq_err_lin_sorted = squared_error_lin[sorted_idx]
sq_err_knn_sorted = squared_error_knn[sorted_idx]

# Step 7: Plot squared errors
plt.figure(figsize=(10, 6))
plt.plot(X_sorted, sq_err_lin_sorted, label='Squared Error (Linear)', color='red', linestyle='--')
plt.plot(X_sorted, sq_err_knn_sorted, label='Squared Error (k-NN)', color='green', linestyle='--')
plt.title('Squared Error of Predictions: $(Y - g(X))^2$')
plt.xlabel('X')
plt.ylabel('Squared Error')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()

# Step 8: Display average squared errors
avg_sq_error_lin = np.mean(squared_error_lin)
avg_sq_error_knn = np.mean(squared_error_knn)

print(f"Average Squared Error (Linear Regression): {avg_sq_error_lin:.3f}")
print(f"Average Squared Error (k-NN Regression): {avg_sq_error_knn:.3f}")
