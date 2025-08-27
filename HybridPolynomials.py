import numpy as np
import matplotlib.pyplot as plt
from numpy.polynomial.legendre import legvander
from numpy.polynomial.chebyshev import chebvander

# Step 1: Generate data
np.random.seed(0)
x = np.linspace(0, 1, 10)
y_true = 2 + 3*x - x**2
y = y_true + 0.1 * np.random.randn(len(x))  # add Gaussian noise

# Step 2: Define higher degree for instability test
degree = 8  # increased degree to test instability

# Helper function to fit and evaluate
def fit_and_eval_poly_basis(x, x_fit, y, basis_func, degree, label):
    V = basis_func(x, degree)
    a = np.linalg.solve(V.T @ V, V.T @ y)
    V_fit = basis_func(x_fit, degree)
    y_fit = V_fit @ a
    return a, y_fit

# Basis generators
def monomial_basis(x, degree):
    return np.vander(x, N=degree + 1, increasing=True)

def shifted_legendre_basis(x, degree):
    return legvander(2 * x - 1, degree)

def shifted_chebyshev_basis(x, degree):
    return chebvander(2 * x - 1, degree)

# Evaluation points
x_fit = np.linspace(0, 1, 400)

# Fit high-degree polynomials
a_mono, y_fit_mono = fit_and_eval_poly_basis(x, x_fit, y, monomial_basis, degree, "Monomial")
a_leg, y_fit_leg = fit_and_eval_poly_basis(x, x_fit, y, shifted_legendre_basis, degree, "Legendre")
a_cheb, y_fit_cheb = fit_and_eval_poly_basis(x, x_fit, y, shifted_chebyshev_basis, degree, "Chebyshev")

# Step 3: RBF functions
def gaussian_rbf(x, c, epsilon=10.0):
    return np.exp(-epsilon**2 * (x - c)**2)

def build_rbf_matrix(x, centers, rbf_func, **kwargs):
    return np.array([[rbf_func(xi, cj, **kwargs) for cj in centers] for xi in x])

epsilon = 10.0
Phi = build_rbf_matrix(x, x, gaussian_rbf, epsilon=epsilon)

# Hybrid with monomial
V_mono = monomial_basis(x, degree)
A_mono = np.block([
    [Phi, V_mono],
    [V_mono.T, np.zeros((V_mono.shape[1], V_mono.shape[1]))]
])
rhs = np.concatenate([y, np.zeros(V_mono.shape[1])])
sol_mono = np.linalg.solve(A_mono, rhs)
lambda_mono = sol_mono[:len(x)]
coeffs_mono = sol_mono[len(x):]
V_fit_mono = monomial_basis(x_fit, degree)
Phi_fit = build_rbf_matrix(x_fit, x, gaussian_rbf, epsilon=epsilon)
y_fit_hybrid_mono = Phi_fit @ lambda_mono + V_fit_mono @ coeffs_mono

# Hybrid with Legendre
V_leg = shifted_legendre_basis(x, degree)
A_leg = np.block([
    [Phi, V_leg],
    [V_leg.T, np.zeros((V_leg.shape[1], V_leg.shape[1]))]
])
rhs = np.concatenate([y, np.zeros(V_leg.shape[1])])
sol_leg = np.linalg.solve(A_leg, rhs)
lambda_leg = sol_leg[:len(x)]
coeffs_leg = sol_leg[len(x):]
V_fit_leg = shifted_legendre_basis(x_fit, degree)
y_fit_hybrid_leg = Phi_fit @ lambda_leg + V_fit_leg @ coeffs_leg

# Hybrid with Chebyshev
V_cheb = shifted_chebyshev_basis(x, degree)
A_cheb = np.block([
    [Phi, V_cheb],
    [V_cheb.T, np.zeros((V_cheb.shape[1], V_cheb.shape[1]))]
])
rhs = np.concatenate([y, np.zeros(V_cheb.shape[1])])
sol_cheb = np.linalg.solve(A_cheb, rhs)
lambda_cheb = sol_cheb[:len(x)]
coeffs_cheb = sol_cheb[len(x):]
V_fit_cheb = shifted_chebyshev_basis(x_fit, degree)
y_fit_hybrid_cheb = Phi_fit @ lambda_cheb + V_fit_cheb @ coeffs_cheb

# Step 4: Plot
plt.figure(figsize=(14, 8))
plt.scatter(x, y, color='black', label='Noisy Data')
plt.plot(x_fit, y_fit_mono, '--', label='High-Degree Monomial Fit')
plt.plot(x_fit, y_fit_leg, '-.', label='High-Degree Legendre Fit')
plt.plot(x_fit, y_fit_cheb, ':', label='High-Degree Chebyshev Fit')
plt.plot(x_fit, y_fit_hybrid_mono, label='Hybrid: Gaussian RBF + Monomial')
plt.plot(x_fit, y_fit_hybrid_leg, label='Hybrid: Gaussian RBF + Legendre')
plt.plot(x_fit, y_fit_hybrid_cheb, label='Hybrid: Gaussian RBF + Chebyshev')
plt.plot(x, y_true, label='True Function', color='gray', linewidth=2, alpha=0.5)

plt.xlabel("x")
plt.ylabel("y")
plt.title("High-Degree Polynomial and Hybrid Fits")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()
