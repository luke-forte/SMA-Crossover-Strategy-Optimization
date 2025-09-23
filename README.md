# SMA Crossover Strategy Backtest & Optimization

![Python](https://img.shields.io/badge/python-3.11-blue.svg)
![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)

A quantitative finance project that develops, backtests, and optimizes a Simple Moving Average (SMA) crossover trading strategy. This project uses historical stock data fetched from Alpaca Markets and leverages the `backtrader` library for robust event-driven backtesting.

## Project Overview

This repository contains the tools to analyse the performance of an SMA crossover strategy, a popular technical analysis indicator. The core objective is to identify the optimal short-term and long-term SMA periods that yield the highest returns and best risk-adjusted performance over a specific historical timeframe. The final results are presented as heatmaps for intuitive analysis.

### Key Features

* **Secure API Handling**: Securely manages Alpaca API credentials using a `config.py` file, which is explicitly ignored by Git to prevent secret leaks.
* **Modular Data Client**: Fetches historical market data via a dedicated `api_client.py` module.
* **Powerful Backtesting Engine**: Utilises the `backtrader` library to run event-driven backtests and parameter optimizations.
* **Performance Analytics**: Calculates key metrics including final portfolio value and the Sharpe Ratio to evaluate both absolute and risk-adjusted returns.
* **Insightful Visualisation**: Automatically generates heatmaps of the optimization results to easily identify the most profitable and risk-efficient parameter combinations.
* **Reproducibility**: Includes a `requirements.txt` file for easy environment setup and ensures consistent development practices.

## Results & Analysis

The optimization process tests a matrix of short-window and long-window SMA parameters. The performance is evaluated based on two key metrics: final portfolio value (absolute returns) and the Sharpe Ratio (risk-adjusted returns).

### Final Portfolio Value

The final portfolio value for each combination is plotted below. Brighter areas indicate more profitable parameter pairs, showing which configurations generated the highest absolute return during the backtest period.

![Optimization Heatmap](optimization_heatmap.png)

### Sharpe Ratio Analysis

The Sharpe Ratio measures the performance of an investment compared to a risk-free asset, after adjusting for its risk. A higher Sharpe Ratio indicates a better risk-adjusted return. This heatmap helps identify strategy configurations that are not just profitable, but also efficient.

![Sharpe Ratio Heatmap](sharpe_ratio_heatmap.png)

This dual analysis provides a more complete picture, allowing for a selection of parameters that balance profitability with risk management.

## Technology Stack

* **Core Libraries**: Python, backtrader, pandas
* **Data & API**: Alpaca Trade API
* **Visualisation**: Matplotlib, Seaborn

## Setup and Usage

Follow these steps to set up and run the project locally.

### 1. Prerequisites

* Python 3.8+
* Git

### 2. Installation

First, clone the repository to your local machine:
```bash
git clone <your-repository-url>
cd <your-repository-folder>
Next, install the required Python packages:
```bash
pip install -r requirements.txt
```

### 3. Configuration

This project requires API keys from Alpaca Markets to fetch data.

1.  Create your own `config.py` file by copying the provided example:
    ```bash
    cp config.example.py config.py
    ```
2.  Open the `config.py` file with a text editor and replace the placeholder text with your personal `ALPACA_API_KEY` and `ALPACA_SECRET_KEY`. [cite_start]This file is listed in `.gitignore` and will not be tracked by Git[cite: 2].

### 4. Running the Project

To run the full analysis, execute the scripts in order:

1.  **Run the backtest and optimization**:
    ```bash
    python sma_crossover_backtest.py
    ```
    This will run the strategy over the historical data for all parameter combinations and create the `sma_optimization_results.csv` file.

2.  **Generate the results heatmap**:
    ```bash
    python plot_optimization_heatmap.py
    ```
    This will read the CSV file and generate the `optimization_heatmap.png` visualization.

## License

This project is licensed under the MIT License. See the `LICENSE` file for details.
