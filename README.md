# Portfolio Risk Analysis Using Monte Carlo Simulation

## Overview

This project looks at the risk and return characteristics of a portfolio consisting of South African equities. Historical stock market data were obtained and used to estimate returns, volatility, and correlations between assets. Monte Carlo simulation was then applied to model future portfolio performance and quantify investment risk.

## Objectives

- Retrieve historical stock market data using Python.
- Calculate daily and annual returns.
- Estimate asset volatility.
- Measure correlations between assets.
- Construct a diversified portfolio.
- Simulate future portfolio performance using Monte Carlo methods.
- Calculate Value at Risk (VaR).
- Calculate Conditional Value at Risk (CVaR).

## Assets Used

- Standard Bank (SBK.JO)
- MTN Group (MTN.JO)

## Methods

### Data Collection

Historical stock price data were downloaded using the Yahoo Finance API through the `yfinance` Python package.

### Data Processing

- Daily returns were calculated from closing prices.
- Anomalous data points were identified and removed.
- Daily statistics were annualized using 252 trading days per year.

### Portfolio Construction

A portfolio was constructed using equal weights:

- 50% Standard Bank
- 50% MTN Group

### Risk Analysis

The following metrics were calculated:

- Expected Return
- Volatility
- Probability of Loss
- Value at Risk (VaR)
- Conditional Value at Risk (CVaR)

### Monte Carlo Simulation

10,000 simulated portfolio outcomes were generated assuming normally distributed returns.

## Results

The portfolio demonstrated the benefits of diversification. Due to the moderate correlation between Standard Bank and MTN, portfolio risk was reduced relative to a single-stock investment while maintaining competitive expected returns.

## Technologies Used

- Python
- NumPy
- Pandas
- Matplotlib
- yfinance
- Jupyter Notebook

## Repository Structure

```
portfolio-risk-analysis/
│
├── Portfolio_Risk_Analysis.ipynb
├── README.md
├── requirements.txt
├── data/
└── figures/
```

## Author

Vutshila Ayliff Baloyi
BSc Astronomy and Astrophysics Student
University of the Witwatersrand
