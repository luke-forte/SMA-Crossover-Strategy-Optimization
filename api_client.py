# -*- coding: utf-8 -*-
"""
Created on Fri Jul  4 18:43:52 2025

@author: Luke Forte
"""

from config import ALPACA_API_KEY, ALPACA_SECRET_KEY
from alpaca.data.historical import StockHistoricalDataClient
from alpaca.data.requests import StockBarsRequest


data_client = StockHistoricalDataClient(ALPACA_API_KEY, ALPACA_SECRET_KEY)

def get_price_data(symbol_ticker, time_frame_unit, start_date):
    request_params = StockBarsRequest(
        symbol_or_symbols=symbol_ticker,
        timeframe=time_frame_unit,
        start=start_date
    )
    bars = data_client.get_stock_bars(request_params)
    return bars.df


