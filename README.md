# Real-Time Market Data Pipeline

## Overview
This project streams live financial market data using Python APIs,
processes incoming data, computes market indicators, and stores
results for analysis.

## Features
- Real-time stock data ingestion
- Continuous streaming pipeline
- Moving average calculations
- Volatility metrics
- CSV-based data storage

## Technologies
- Python
- Pandas
- NumPy
- yFinance

## Run Project

Install dependencies:

```bash
pip install -r requirements.txt

# Run streaming:

python src/stream_data.py

# Run indicators:

python src/indicators.py