# stock-price-sim

A small project demonstrating stock price simulation using the Geometric Brownian Motion model with NumPy.

## Project Description

This project provides a Python script that simulates potential future stock price paths. It utilizes the Geometric Brownian Motion (GBM) model, a widely used mathematical model for financial markets, to generate plausible price movements. The simulation parameters like initial price, drift, volatility, and time steps can be easily adjusted.

A simple HTML file is included to display a sample simulation output, acting as a static report.

## Technologies Used

*   Python 3
*   NumPy (for numerical operations and random number generation)
*   HTML (for displaying sample results)

## How to Run

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/your-username/stock-price-sim.git
    cd stock-price-sim
    ```

2.  **Install dependencies:**
    Make sure you have Python 3 and pip installed. Then install NumPy:
    ```bash
    pip install numpy
    ```

3.  **Run the simulation:**
    Execute the Python script to generate stock price paths and print them to the console:
    ```bash
    python simulate.py
    ```
    The script will output simulation parameters and sample price paths.

4.  **View sample output in browser:**
    Open the `index.html` file in your web browser to see a pre-generated example of a simulated stock price path:
    ```bash
    # On most systems, you can just open it
    your_browser index.html
    ```
    (Replace `your_browser` with `google-chrome`, `firefox`, `open`, `start`, etc., depending on your OS).

## Customization

You can modify the parameters in `simulate.py` (e.g., `S0`, `MU`, `SIGMA`, `N_STEPS`, `N_SIMS`) to experiment with different simulation scenarios.
