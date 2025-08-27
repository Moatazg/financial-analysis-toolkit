import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

# Time grid
t_span = [0, 1]
t_eval = np.linspace(0, 1, 100)

# === 1. Euler–Lagrange ===
# Since u = ẋ, L = 0.5 * ẋ²
# Euler-Lagrange: d/dt (∂L/∂ẋ) = ∂L/∂x ⇒ ẍ = 0

def euler_lagrange_solution(t):
    # Linear interpolation: x(t) = t
    return t

x_EL = euler_lagrange_solution(t_eval)
u_EL = np.gradient(x_EL, t_eval)

# === 2. Pontryagin Maximum Principle (PMP) ===
# H = p * u + 0.5 * u² → maximize H w.r.t u
# ⇒ ∂H/∂u = p + u = 0 ⇒ u = -p
# Dynamics: ẋ = u, ṗ = 0

def pmp_system(t, y):
    x, p = y
    u = -p
    dxdt = u
    dpdt = 0
    return [dxdt, dpdt]

# Initial: x(0) = 0, but we don't know p(0). Use shooting.
def shoot_p0(p0_guess):
    sol = solve_ivp(pmp_system, t_span, [0, p0_guess], t_eval=t_eval)
    x1 = sol.y[0, -1]
    return x1 - 1  # target: x(1) = 1

# Simple binary search to find p0
p0_low, p0_high = -10, 10
for _ in range(20):
    p0_mid = 0.5 * (p0_low + p0_high)
    val = shoot_p0(p0_mid)
    if val > 0:
        p0_high = p0_mid
    else:
        p0_low = p0_mid

# Solve with final p0
sol_pmp = solve_ivp(pmp_system, t_span, [0, p0_mid], t_eval=t_eval)
x_PMP = sol_pmp.y[0]
p_PMP = sol_pmp.y[1]
u_PMP = -p_PMP

# === Plotting ===
plt.figure(figsize=(12, 6))

plt.subplot(1, 2, 1)
plt.plot(t_eval, x_EL, label='x(t) (Euler–Lagrange)')
plt.plot(t_eval, x_PMP, '--', label='x(t) (PMP)')
plt.title('State trajectory')
plt.xlabel('t')
plt.ylabel('x(t)')
plt.legend()

plt.subplot(1, 2, 2)
plt.plot(t_eval, u_EL, label='u(t) = ẋ (Euler–Lagrange)')
plt.plot(t_eval, u_PMP, '--', label='u(t) = -p (PMP)')
plt.title('Control / Velocity')
plt.xlabel('t')
plt.ylabel('u(t)')
plt.legend()

plt.tight_layout()
plt.show()
