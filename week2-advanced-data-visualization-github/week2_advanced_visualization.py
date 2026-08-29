import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("flights.csv")
df["date"] = pd.to_datetime(df["year"].astype(str) + "-" + df["month"])
df["rolling_12"] = df["passengers"].rolling(12).mean()

# 1. Long-term trend
plt.plot(df["date"], df["passengers"], label="Monthly passengers")
plt.plot(df["date"], df["rolling_12"], label="12-month rolling average", linewidth=3)
plt.title("Long-Term Growth in Air Travel Demand")
plt.legend(); plt.show()

# 2. Seasonality
df["month_num"] = df["date"].dt.month
sns.lineplot(data=df, x="month_num", y="passengers", marker="o")
plt.title("Seasonal Passenger Profile"); plt.show()

# 3. Heatmap
pivot = df.pivot(index="month", columns="year", values="passengers")
sns.heatmap(pivot, annot=True, fmt="d", cmap="YlGnBu")
plt.title("Monthly Passenger Heatmap"); plt.show()

# 4. Annual totals
df.groupby("year")["passengers"].sum().plot(kind="bar")
plt.title("Annual Passenger Volume"); plt.show()

# 5. Monthly variability
sns.boxplot(data=df, x="month", y="passengers")
plt.title("Monthly Variability"); plt.xticks(rotation=35); plt.show()
