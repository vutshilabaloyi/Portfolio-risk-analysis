#!/usr/bin/env python
# coding: utf-8

# In[1]:


import numpy as np
import yfinance as yf
import matplotlib.pyplot as plt
import pandas as pd


# In[2]:


get_ipython().system('pip install yfinance')


# # Standrad Bank

# In[3]:


stock = yf.Ticker("SBK.JO")
data = stock.history(period = "5y")
data.head()

data["Close"].plot()

plt.title("Standard Bank Share Price")
plt.ylabel("Price (R)")
plt.show()

data["Daily Return"] = data["Close"].pct_change()
data["Daily Return"].head()

returns = data["Daily Return"].dropna()

filtered_returns = returns[returns.abs()<0.2]

mu_daily = filtered_returns.mean()
ave_annual_return = 252 * mu_daily
print("The annual average return rate in % is:",100 * ave_annual_return)

sigma_daily = filtered_returns.std()
sigma_annual_return = np.sqrt(252) * sigma_daily
print("The annual standard deviation in % is:",100 * sigma_annual_return)

invested = float(input("Investment amaount: R"))
invested_amount = invested

return_rate = ave_annual_return #percentage of invested money that is added or subtracted to the investment, it is the average return rate
uncertainity = sigma_annual_return #standard diviation as to how spread out the return rate can be from the original given rate
runs = 10000 #number of random return rates used

random_return_rates = np.random.normal(return_rate, uncertainity, runs) #this gives random return rates of up to the same value as runs, giving many investment outcomes
final_amounts = invested_amount + random_return_rates * invested_amount

loss_prob = np.mean(final_amounts < invested_amount)
print("Probalitiy of loss:", loss_prob)

gain_prob = np.mean(final_amounts > invested_amount)
print("Probalitiy of gain:",gain_prob)

expected_return = round(np.mean(final_amounts), 2)
print(f"Estimated return from the investment: R{expected_return:.2f}")

confidence_level = float(input("Your confidence level in %:"))
tail_percentage = 100 - confidence_level #percentage of the worst outcome amounts
VaR = np.percentile(final_amounts, tail_percentage)
loss = invested_amount - VaR
print(f"Worst case expected loss ({tail_percentage} % VaR): R{loss:.2f}")


tail_outcomes = final_amounts[final_amounts <= VaR]
CVaR = np.mean(tail_outcomes)
loss_CVaR = invested_amount - CVaR
print(f"CVaR: R{loss_CVaR:.2f}")


# # MTN

# In[4]:


stock_mtn = yf.Ticker("MTN.JO")
data1 = stock_mtn.history(period = "5y")
data1.head()

data1["Close"].plot()

plt.title("MTN Share Price")
plt.ylabel("Price (R)")
plt.show()

data1["Daily Return"] = data1["Close"].pct_change()
data1["Daily Return"].head()

returns1 = data1["Daily Return"].dropna()

filtered_returns1 = returns1[returns1.abs()<0.2]

mu_daily1 = filtered_returns1.mean()
ave_annual_return1 = 252 * mu_daily1
print("The annual average return rate in % is:",100 * ave_annual_return1)

sigma_daily1 = filtered_returns1.std()
sigma_annual_return1 = np.sqrt(252) * sigma_daily1
print("The annual standard deviation in % is:",100 * sigma_annual_return1)

invested1 = float(input("Investment amaount: R"))
invested_amount1 = invested1

return_rate1 = ave_annual_return1 #percentage of invested money that is added or subtracted to the investment, it is the average return rate
uncertainity1 = sigma_annual_return1 #standard diviation as to how spread out the return rate can be from the original given rate
runs = 10000 #number of random return rates used

random_return_rates1 = np.random.normal(return_rate1, uncertainity1, runs) #this gives random return rates of up to the same value as runs, giving many investment outcomes
final_amounts1 = invested_amount1 + random_return_rates1 * invested_amount1

loss_prob1 = np.mean(final_amounts1 < invested_amount1)
print("Probalitiy of loss:", loss_prob1)

gain_prob1 = np.mean(final_amounts1 > invested_amount1)
print("Probalitiy of gain:",gain_prob1)

expected_return1 = round(np.mean(final_amounts1), 2)
print(f"Estimated return from the investment: R{expected_return1:.2f}")

confidence_level1 = float(input("Your confidence level in %:"))
tail_percentage1 = 100 - confidence_level1 #percentage of the worst outcome amounts
VaR1 = np.percentile(final_amounts1, tail_percentage1)
loss1 = invested_amount1 - VaR1
print(f"Worst case expected loss ({tail_percentage1} % VaR): R{loss1:.2f}")


tail_outcomes1 = final_amounts1[final_amounts1 <= VaR1]
CVaR1 = np.mean(tail_outcomes1)
loss_CVaR1 = invested_amount1 - CVaR1
print(f"CVaR: R{loss_CVaR1:.2f}")


# # Portfolio risk model

# In[5]:


returns_df = pd.DataFrame({"SBK": filtered_returns, "MTN": filtered_returns1})
returns_df.head()
returns_df.corr()


# In[11]:


port_returns = 0.5 * returns_df["SBK"] + 0.5 * returns_df["MTN"]

mu_daily_port = port_returns.mean()
ave_annual_return_port = 252 * mu_daily_port
print("The portfolio annual average return rate in % is:",100 * ave_annual_return_port)

sigma_daily_port = port_returns.std()
sigma_annual_return_port = np.sqrt(252) * sigma_daily_port
print("The portfolio annual standard deviation in % is:",100 * sigma_annual_return_port)


invested_port = float(input("Investment amaount: R"))
invested_amount_port = invested_port

return_rate_port = ave_annual_return_port #percentage of invested money that is added or subtracted to the investment, it is the average return rate
uncertainity_port = sigma_annual_return_port #standard diviation as to how spread out the return rate can be from the original given rate
runs = 10000 #number of random return rates used

random_return_rates_port = np.random.normal(return_rate_port, uncertainity_port, runs) #this gives random return rates of up to the same value as runs, giving many investment outcomes
final_amounts_port = invested_amount_port + random_return_rates_port * invested_amount_port

loss_prob_port = np.mean(final_amounts_port < invested_amount_port)
print("Probalitiy of loss:", loss_prob_port)

gain_prob_port = np.mean(final_amounts_port > invested_amount_port)
print("Probalitiy of gain:",gain_prob_port)

expected_return_port = round(np.mean(final_amounts_port), 2)
print(f"Estimated return from the investment: R{expected_return_port:.2f}")

confidence_level_port = float(input("Your confidence level in %:"))
tail_percentage_port = 100 - confidence_level_port #percentage of the worst outcome amounts
VaR_port = np.percentile(final_amounts_port, tail_percentage_port)
loss_port = invested_amount_port - VaR_port
print(f"Worst case expected loss ({tail_percentage_port} % VaR): R{loss_port:.2f}")

tail_outcomes_port = final_amounts_port[final_amounts_port <= VaR_port]
CVaR_port = np.mean(tail_outcomes_port)
loss_CVaR_port = invested_amount_port - CVaR_port
print(f"CVaR: R{loss_CVaR_port:.2f}")


# # Comparisons

# In[12]:


table = pd.DataFrame({
    "": [
        "Invest amount (R)",
        "Annual Return (%)",
        "Annual Volatility (%)",
        "Probability of Loss (%)",
        "VaR Loss (R)",
        "CVaR Loss (R)"
    ],
    "SBK": [
        invested_amount,
        100*ave_annual_return,
        100*sigma_annual_return,
        100*loss_prob,
        loss,
        loss_CVaR
    ], 
    "MTN": [
        invested_amount1,
        100*ave_annual_return1,
        100*sigma_annual_return1,
        100*loss_prob1,
        loss1,
        loss_CVaR1
    ],
    "Portfolio": [
        invested_amount_port,
        100*ave_annual_return_port,
        100*sigma_annual_return_port,
        100*loss_prob_port,
        loss_port,
        loss_CVaR_port
    ]
})

results = table.round(2)

print(results)


# ### Due to diversification, the portfolio showed a lower risk than a single-stock investment. The fact that MTN and Standard Bank have a correlation close to 0.37 allows the portfolio volatility to be slightly lower while comparable expected results are still maintained. The Monte Carlo simulation method was used to get the probability of loss, VaR and CVaR.
