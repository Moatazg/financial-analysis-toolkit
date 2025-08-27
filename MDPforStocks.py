import numpy as np

# Parameters
states = 4
actions = 3
gamma = 0.9
epsilon = 1e-4
investment = 10000  # Initial investment in dollars

# Transition matrix (same for all actions)
P0 = np.array([
    [0.3, 0.2, 0.3, 0.2],  # From state 0
    [0.2, 0.5, 0.2, 0.1],  # From state 1
    [0.2, 0.2, 0.4, 0.2],  # From state 2
    [0.1, 0.1, 0.2, 0.6]   # From state 3
])
P = [P0.copy() for _ in range(actions)]

# Reward matrix in fractional returns (e.g., 0.01 = 1%)
R_fraction = np.array([
    [-0.02, -0.01, -0.03],
    [-0.01,  0.00,  0.01],
    [ 0.02,  0.01,  0.02],
    [ 0.01,  0.01,  0.03]
])

# Convert fractional returns to cash rewards
R = R_fraction * investment

# Initialize value function and policy
V = np.zeros(states)
policy = np.zeros(states, dtype=int)

# Value Iteration
while True:
    delta = 0
    V_new = np.zeros(states)
    for s in range(states):
        Q_sa = np.zeros(actions)
        for a in range(actions):
            Q_sa[a] = R[s, a] + gamma * np.dot(P[a][s], V)
        V_new[s] = np.max(Q_sa)
        policy[s] = np.argmax(Q_sa)
        delta = max(delta, abs(V_new[s] - V[s]))
    V = V_new
    if delta < epsilon:
        break

print(V, policy)
