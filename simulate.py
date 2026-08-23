import numpy as np

def simulate_gbm(s0, mu, sigma, dt, n_steps, n_simulations):
    """
    Simulates stock prices using Geometric Brownian Motion.

    s0: Initial stock price
    mu: Drift (expected return)
    sigma: Volatility
    dt: Time step (e.g., 1/252 for daily steps in a year)
    n_steps: Number of time steps
    n_simulations: Number of simulation paths
    """
    price_paths = np.zeros((n_steps + 1, n_simulations))
    price_paths[0] = s0

    Z = np.random.standard_normal((n_steps, n_simulations))

    for t in range(1, n_steps + 1):
        price_paths[t] = price_paths[t-1] * np.exp(
            (mu - 0.5 * sigma**2) * dt + sigma * np.sqrt(dt) * Z[t-1]
        )
    return price_paths

if __name__ == "__main__":
    # Simulation parameters
    S0 = 100        # Initial stock price
    MU = 0.10       # Annual drift (expected return)
    SIGMA = 0.20    # Annual volatility
    T = 1           # Total time in years
    N_STEPS = 252   # Number of daily steps (e.g., trading days in a year)
    DT = T / N_STEPS # Time step size
    N_SIMS = 3      # Number of simulation paths

    print("Simulating stock prices using Geometric Brownian Motion...\n")
    print(f"Initial Price (S0): {S0}")
    print(f"Annual Drift (Mu): {MU}")
    print(f"Annual Volatility (Sigma): {SIGMA}")
    print(f"Time Steps (N_STEPS): {N_STEPS} (e.g., days)")
    print(f"Number of Simulations (N_SIMS): {N_SIMS}\n")

    simulated_prices = simulate_gbm(S0, MU, SIGMA, DT, N_STEPS, N_SIMS)

    print("Sample simulation paths (first 5 steps and last step for each):\n")
    for i in range(N_SIMS):
        print(f"--- Simulation Path {i+1} ---")
        print("Start:", simulated_prices[0, i])
        print("First 5 steps:", np.round(simulated_prices[1:6, i], 2))
        print(f"Final price (Day {N_STEPS}):", np.round(simulated_prices[-1, i], 2))
        print("-" * 20)

    print("\n--- Full Path for first simulation (first 10 and last 10 values) ---")
    print("Example path (truncated for display):")
    print(np.round(simulated_prices[:10, 0], 2).tolist())
    print("...")
    print(np.round(simulated_prices[-10:, 0], 2).tolist())
