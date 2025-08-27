import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp
from scipy.optimize import minimize_scalar

# Define the time horizon
t0, t1 = 0.0, 1.0
time_eval = np.linspace(t0, t1, 100)

# Target final state
x_target = 1.0

# --- 1. Classical Calculus of Variations Problem ---
# Minimize ∫₀¹ (1/2) * (dx/dt)^2 dt, with x(0)=0, x(1)=1

def variational_trajectory(t):
    # For this simple quadratic integrand, the minimizing curve is linear
    return t  # satisfies x(0)=0, x(1)=1

x_variational = variational_trajectory(time_eval)
u_variational = np.gradient(x_variational, time_eval)  # dx/dt

# --- 2. Deterministic Optimal Control Problem ---
# Minimize ∫₀¹ (1/2) * u(t)^2 dt, subject to dx/dt = u(t), x(0)=0, x(1)=1

def control_cost(u_val):
    # Constant control input
    def dynamics(t, x): return [u_val]
    sol = solve_ivp(dynamics, [t0, t1], [0.0], t_eval=[t1])
    x_final = sol.y[0, -1]
    if abs(x_final - x_target) > 1e-3:
        return 1e6  # Penalize invalid final states
    return 0.5 * u_val**2  # Constant u over [0,1]

res = minimize_scalar(control_cost, bounds=(-10, 10), method='bounded')
u_opt = res.x

# Solve for trajectory with optimal control
def opt_dynamics(t, x): return [u_opt]
sol_opt = solve_ivp(opt_dynamics, [t0, t1], [0.0], t_eval=time_eval)
x_control = sol_opt.y[0]

# Plot both solutions
plt.plot(time_eval, x_variational, label='Variational Solution (Linear)', linestyle='--')
plt.plot(time_eval, x_control, label='Optimal Control Solution', linestyle='-')
plt.xlabel("Time")
plt.ylabel("State x(t)")
plt.title("Comparison: Calculus of Variations vs Optimal Control")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()
