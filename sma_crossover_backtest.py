# -*- coding: utf-8 -*-
"""
Created on Tue Aug 05 16:20:00 2025

@author: Luke Forte
"""
import api_client
import backtrader as bt
import matplotlib.pyplot as plt
from alpaca.data.timeframe import TimeFrame
import pandas as pd
import datetime

# --- STRATEGY DEFINITION ---
class SmaCross(bt.Strategy):
    params = (
        ("short_sma", 30),
        ("long_sma", 100),
    )
    def __init__(self):
        self.short_sma = bt.indicators.SimpleMovingAverage(
            self.data.close, period=self.p.short_sma
        )
        self.long_sma = bt.indicators.SimpleMovingAverage(
            self.data.close, period=self.p.long_sma
        )
        self.crossover = bt.indicators.CrossOver(self.short_sma, self.long_sma)
        self.order = None
    
    def next(self):
        if not self.position and self.crossover > 0:
                self.order = self.buy()
        if self.position and self.crossover < 0:
                self.order = self.sell()


# --- ALL EXECUTION CODE GOES INSIDE THIS BLOCK ---
if __name__ == "__main__":
    
    # --- Fetch data ONCE in the main process ---
    print("Fetching data from API...")
    try:
        spy_df = api_client.get_price_data("SPY", TimeFrame.Hour, "2025-01-01")
    except (NameError, ImportError):
        print("Warning: 'api_client' not found. Using dummy data for demonstration.")
        dates = pd.date_range(start="2025-01-01", periods=2000, freq='H')
        close = 100 + pd.Series(range(2000)).cumsum() * 0.01 + pd.Series(range(2000)).apply(lambda x: x % 100)
        spy_df = pd.DataFrame({
            'open': close, 'high': close, 'low': close, 'close': close, 'volume': 1000
        }, index=dates)


    if isinstance(spy_df.index, pd.MultiIndex):
        spy_df = spy_df.reset_index()
        spy_df['datetime'] = pd.to_datetime(spy_df['timestamp'])
        spy_df = spy_df.set_index('datetime')
    
    print("Data fetching complete.")

    # --- Set up the backtest ---
    # CORRECTED THE TYPO ON THIS LINE
    cerebro = bt.Cerebro()
    cerebro.optstrategy(
                        SmaCross,
                        short_sma=range(2, 61, 2),
                        long_sma=range(40, 251, 5)
                        )
    
    cerebro.adddata(bt.feeds.PandasData(dataname=spy_df))
    cerebro.broker.setcash(100000.0)
    cerebro.addsizer(bt.sizers.AllInSizer, percents=100)

    # --- Add Analyzers ---
    cerebro.addanalyzer(bt.analyzers.TradeAnalyzer, _name='tradeanalyzer')
    cerebro.addanalyzer(bt.analyzers.PyFolio, _name='pyfolio')

    print("Running optimization...")
    results = cerebro.run(optreturn=True)
    print("Optimization complete.")

    # --- THE FINAL ANALYSIS LOOP ---
    results_list = []
    for run in results:
        result_obj = run[0]
        
        analysis = result_obj.analyzers.tradeanalyzer.get_analysis()
        
        pnl = analysis.pnl.net.total if 'pnl' in analysis and 'pnl' in analysis and analysis.pnl.net is not None else 0.0
        trade_count = analysis.total.total if 'total' in analysis else 0
        final_value = cerebro.broker.startingcash + pnl

        # --- Manual Sharpe Ratio Calculation using PyFolio output ---
        pyfolio_analysis = result_obj.analyzers.pyfolio.get_analysis()
        
        # CORRECTED: Explicitly convert the returned OrderedDict to a pandas Series
        returns = pd.Series(pyfolio_analysis['returns'])
        
        sharpe_ratio = 0.0
        # Check for sufficient data and non-zero volatility
        if len(returns) > 1 and returns.std() != 0:
            # Calculate the raw Sharpe for the period (per-hour Sharpe)
            sharpe_ratio = returns.mean() / returns.std()
        
        results_list.append({
            'short_sma': result_obj.p.short_sma,
            'long_sma': result_obj.p.long_sma,
            'value': final_value, 
            'sharpe_ratio': sharpe_ratio,
            'trades': trade_count
        })

    results_df = pd.DataFrame(results_list)
    
    output_file = 'sma_optimization_results.csv'
    results_df.to_csv(output_file, index=False)

    print("\n--- Final Results DataFrame (Sorted by Sharpe Ratio) ---")
    print(results_df.sort_values('sharpe_ratio', ascending=False))
    print(f"\nResults successfully saved to {output_file}")

