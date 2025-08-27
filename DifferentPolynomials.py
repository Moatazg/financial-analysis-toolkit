import numpy as np
import matplotlib.pyplot as plt

# Step 1: Generate data
np.random.seed(0)
x = np.linspace(0, 1, 10)
y_true = 2 + 3*x - x**2
y = y_true + 0.1 * np.random.randn(len(x))  # add Gaussian noise

# Step 2: Polynomial fitting
degree = 2
V = np.vander(x, N=degree + 1, increasing=True)

# Normal Equations
VT_V = V.T @ V
VT_y = V.T @ y
a_normal = np.linalg.solve(VT_V, VT_y)

# QR Decomposition
Q, R = np.linalg.qr(V)
a_qr = np.linalg.solve(R, Q.T @ y)

# SVD
U, S, WT = np.linalg.svd(V, full_matrices=False)
S_inv = np.diag(1/S)
a_svd = WT.T @ S_inv @ U.T @ y

# Step 3: RBF Functions
def gaussian_rbf(x, c, epsilon=10.0):
    return np.exp(-epsilon**2 * (x - c)**2)

def wendland_rbf(x, c, radius=0.2):
    r = np.abs(x - c) / radius
    return np.where(r < 1, (1 - r)**4 * (4*r + 1), 0)

def build_rbf_matrix(x, centers, rbf_func, **kwargs):
    return np.array([[rbf_func(xi, cj, **kwargs) for cj in centers] for xi in x])

# Step 4: RBF Interpolation (Gaussian)
epsilon = 10.0
Phi_gauss = build_rbf_matrix(x, x, gaussian_rbf, epsilon=epsilon)
rbf_weights_gauss = np.linalg.solve(Phi_gauss, y)

# Step 5: RBF Interpolation (Wendland)
radius = 0.3
Phi_wendland = build_rbf_matrix(x, x, wendland_rbf, radius=radius)
rbf_weights_wendland = np.linalg.solve(Phi_wendland, y)

# Step 6: Regularized RBF (Gaussian with ridge)
lam = 1e-3
rbf_weights_reg = np.linalg.solve(Phi_gauss.T @ Phi_gauss + lam * np.eye(len(x)), Phi_gauss.T @ y)

# Step 7: RBF + Polynomial Hybrid
A = np.block([
    [Phi_gauss, V],
    [V.T, np.zeros((V.shape[1], V.shape[1]))]
])
rhs = np.concatenate([y, np.zeros(V.shape[1])])
solution = np.linalg.solve(A, rhs)
rbf_lambda_hybrid = solution[:len(x)]
poly_coeffs_hybrid = solution[len(x):]

# Step 8: Evaluation
x_fit = np.linspace(0, 1, 200)
V_fit = np.vander(x_fit, N=degree + 1, increasing=True)

y_fit_normal = V_fit @ a_normal
y_fit_qr = V_fit @ a_qr
y_fit_svd = V_fit @ a_svd

Phi_fit_gauss = build_rbf_matrix(x_fit, x, gaussian_rbf, epsilon=epsilon)
y_fit_rbf_gauss = Phi_fit_gauss @ rbf_weights_gauss

Phi_fit_wendland = build_rbf_matrix(x_fit, x, wendland_rbf, radius=radius)
y_fit_rbf_wendland = Phi_fit_wendland @ rbf_weights_wendland

y_fit_rbf_reg = Phi_fit_gauss @ rbf_weights_reg

y_fit_hybrid = Phi_fit_gauss @ rbf_lambda_hybrid + V_fit @ poly_coeffs_hybrid

# Step 9: Plot
plt.figure(figsize=(14, 8))
plt.scatter(x, y, color='black', label='Noisy Data')
plt.plot(x_fit, y_fit_normal, '--', label='Poly: Normal Eq.')
plt.plot(x_fit, y_fit_qr, '-.', label='Poly: QR')
plt.plot(x_fit, y_fit_svd, ':', label='Poly: SVD')
plt.plot(x_fit, y_fit_rbf_gauss, label='RBF: Gaussian')
plt.plot(x_fit, y_fit_rbf_reg, '--', label='RBF: Gaussian + Regularization')
plt.plot(x_fit, y_fit_rbf_wendland, label='RBF: Wendland (compact)')
plt.plot(x_fit, y_fit_hybrid, '--', label='Hybrid: RBF + Poly')
plt.plot(x, y_true, label='True Function', color='gray', linewidth=2, alpha=0.5)

plt.xlabel("x")
plt.ylabel("y")
plt.title("Polynomial vs RBF (Gaussian, Wendland) vs Hybrid")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()
