# File: plot_results.py

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

def create_heatmap(results_file='sma_optimization_results.csv'):
    """
    Loads optimization results from a CSV file and plots a heatmap.
    """
    # --- Step 1: Load the results from the file ---
    try:
        results_df = pd.read_csv(results_file)
    except FileNotFoundError:
        print(f"Error: The file '{results_file}' was not found.")
        print("Please run 'run_backtest.py' first to generate the results file.")
        return

    print("Loaded data:")
    print(results_df.head()) # .head() shows the first 5 rows

    # --- Step 2: Pivot the DataFrame to create the grid ---
    heatmap_data = results_df.pivot(index='long_sma', columns='short_sma', values='value')
    
    # --- Step 3: Create the heatmap plot ---
    plt.figure(figsize=(12, 8))

    sns.heatmap(
        heatmap_data, 
        annot=False,
        fmt=".0f",
        cmap='viridis',
        linewidths=.5
    )
    
    plt.title('SMA Cross Optimization Heatmap (Final Portfolio Value)', fontsize=16)
    plt.xlabel('Short SMA Period', fontsize=12)
    plt.ylabel('Long SMA Period', fontsize=12)
    
    plt.savefig('optimization_heatmap.png')
    print(f"\nSuccess! Heatmap saved to optimization_heatmap.png")
    
    plt.show()
    plt.close()

def create_sharpe(results_file='sma_optimization_results.csv'):
    """
    Loads optimization results from a CSV file and plots a heatmap.
    """
    # --- Step 1: Load the results from the file ---
    try:
        results_df = pd.read_csv(results_file)
    except FileNotFoundError:
        print(f"Error: The file '{results_file}' was not found.")
        print("Please run 'run_backtest.py' first to generate the results file.")
        return

    print("Loaded data:")
    print(results_df.head()) # .head() shows the first 5 rows

    # --- Step 2: Pivot the DataFrame to create the grid ---
    heatmap_data = results_df.pivot(index='long_sma', columns='short_sma', values='sharpe_ratio')
    
    # --- Step 3: Create the heatmap plot ---
    plt.figure(figsize=(12, 8))

    sns.heatmap(
        heatmap_data, 
        annot=False,
        fmt=".0f",
        cmap='viridis',
        linewidths=.5
    )
    
    plt.title('SMA Cross Optimization Heatmap (sharpe ratio)', fontsize=16)
    plt.xlabel('Short SMA Period', fontsize=12)
    plt.ylabel('Long SMA Period', fontsize=12)
    
    plt.savefig('sharpe_ratio_heatmap.png')
    print(f"\nSuccess! Heatmap saved to optimization_heatmap.png")
    
    plt.show()
    plt.close()


if __name__ == '__main__':
    create_heatmap()
    create_sharpe()