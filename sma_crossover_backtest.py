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
    spy_df = api_client.get_price_data("SPY", TimeFrame.Hour, "2025-01-01")

    if isinstance(spy_df.index, pd.MultiIndex):
        spy_df = spy_df.reset_index()
        spy_df['datetime'] = pd.to_datetime(spy_df['timestamp'])
        spy_df = spy_df.set_index('datetime')
    
    print("Data fetching complete.")

    # --- Set up the backtest ---
    cerebro = bt.Cerebro()
    cerebro.optstrategy(
                        SmaCross,
                        short_sma=range(2, 61, 2),
                        long_sma=range(40, 251, 5)
                        )
    
    cerebro.adddata(bt.feeds.PandasData(dataname=spy_df))
    cerebro.broker.setcash(100000.0)
    cerebro.addsizer(bt.sizers.AllInSizer, percents=100)

    # --- THE NEW STRATEGY: Add an Analyzer ---
    # We will explicitly track our performance using a TradeAnalyzer.
    # The _name is important for accessing it later.
    cerebro.addanalyzer(bt.analyzers.TradeAnalyzer, _name='tradeanalyzer')

    print("Running optimization...")
    results = cerebro.run(optreturn=True)
    print("Optimization complete.")

    # --- THE FINAL ANALYSIS LOOP ---
    # This loop gets the results directly from the analyzer, which is reliable.
    results_list = []
    for run in results:
        # Get the result object from the inner list
        result_obj = run[0]
        
        # Get the analysis dictionary from the attached analyzer.
        # The analyzer results are stored in a list, so we access the first one.
        analysis = result_obj.analyzers[0].get_analysis()
        
        # Extract the total profit/loss. Check if trades were made.
        pnl = analysis.pnl.net.total if 'pnl' in analysis and analysis.pnl.net.total is not None else 0.0
        
        # Calculate the final portfolio value from starting cash + PnL
        final_value = cerebro.broker.startingcash + pnl

        results_list.append({
            'short_sma': result_obj.p.short_sma,
            'long_sma': result_obj.p.long_sma,
            'value': final_value 
        })

    results_df = pd.DataFrame(results_list)
    print("\n--- Optimization Results ---")
    print(results_df)

    output_file = 'sma_optimization_results.csv'
    results_df.to_csv(output_file, index=False)
    print("\n--- Final Results DataFrame ---")
    print(results_df)
    print(f"\nResults successfully saved to {output_file}")


    