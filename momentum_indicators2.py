import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Load SPY-like data from CSV
data = pd.read_csv("SPY_fake_data.csv", parse_dates=["Date"], index_col="Date")

# Parameters
lookback = 20

# Time-Series Momentum (TSMOM): log return over lookback period
data['TSMOM'] = np.log(data['Close'] / data['Close'].shift(lookback))

# Rolling volatility (for normalization in XSMOM)
data['Volatility'] = data['Close'].pct_change().rolling(window=lookback).std()

# --- Cross-Sectional Momentum (XSMOM) ---

# Simulate a universe of 5 assets by slightly modifying the SPY series
universe = {}
for i in range(5):
    shifted = data.copy()
    shifted['Close'] = shifted['Close'] * (1 + 0.01 * i)  # simulate slight difference
    shifted['XSMOM'] = np.log(shifted['Close'] / shifted['Close'].shift(lookback))
    shifted['Score'] = shifted['XSMOM'] / shifted['Volatility']
    universe[f'Asset_{i+1}'] = shifted

# Combine all into a multi-index DataFrame
panel = pd.concat({k: df for k, df in universe.items()}, axis=1)

# Pick a date (last available) to show rankings
sample_date = panel.index[-1]
xsmom_scores = {
    asset: panel[asset]['Score'].loc[sample_date]
    for asset in universe
}
xsmom_sorted = sorted(xsmom_scores.items(), key=lambda x: -x[1])

print(f"\nCross-sectional momentum ranking on {sample_date.date()}:")
for rank, (asset, score) in enumerate(xsmom_sorted, 1):
    print(f"{rank}. {asset} — Score: {score:.4f}")

# --- Plot TSMOM for original SPY series ---
tsmom_data = data.dropna(subset=['TSMOM'])

plt.figure(figsize=(12, 4))
plt.plot(tsmom_data.index, tsmom_data['TSMOM'], label='TSMOM (SPY)', color='blue')
plt.axhline(0, linestyle='--', color='gray')
plt.title('Time-Series Momentum (20-day log return)')
plt.xlabel('Date')
plt.ylabel('TSMOM')
plt.legend()
plt.tight_layout()
plt.show()
