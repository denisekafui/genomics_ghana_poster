import pandas as pd
import matplotlib.pyplot as plt
from statsmodels.stats.proportion import proportion_confint

data = pd.read_csv("pf8_clean.csv")

# Keep Upper East only
data = data[(data["Country"] == "Ghana") & (data["Admin level 1"] == "Upper East")]

# Keep samples where the crt result could be read ("-" means it could not)
data = data[data["crt_76[K]"] != "-"].copy()
data["Year"] = data["Year"].astype(int)
print("Samples with a crt result:", len(data))

# A sample is a carrier if its result contains the letter T
data["carrier"] = data["crt_76[K]"].str.contains("T")

# For each year: n = number of samples, k = number of carriers
by_year = data.groupby("Year")["carrier"].agg(n="count", k="sum")
by_year["percent"] = by_year["k"] / by_year["n"] * 100

# The uncertainty range (95% confidence interval) for each year
low, high = proportion_confint(by_year["k"], by_year["n"], method="wilson")
by_year["low"] = low * 100
by_year["high"] = high * 100
print(by_year.round(1))

# Draw the chart
plt.rcParams["font.size"] = 26
plt.figure(figsize=(14, 7.5))
plt.plot(by_year.index, by_year["percent"], marker="o", markersize=12,
         linewidth=5, color="#D55E00")
plt.fill_between(by_year.index, by_year["low"], by_year["high"],
                 color="#D55E00", alpha=0.2)

# Show the number of samples (n) under each year
labels = []
for year in by_year.index:
    labels.append(str(year) + "\nn=" + str(by_year.loc[year, "n"]))
plt.xticks(by_year.index, labels, fontsize=20)

plt.xlabel("Year")
plt.ylabel("Infections with crt K76T (%)")
plt.title("Chloroquine resistance, Upper East, Ghana")
plt.ylim(0, 62)
# Make the chart cleaner
ax = plt.gca()                                  # the chart we are drawing on
ax.spines["top"].set_visible(False)             # remove the top border
ax.spines["right"].set_visible(False)           # remove the right border
ax.grid(axis="y", color="#E5E7EB")              # faint horizontal lines
ax.set_axisbelow(True)                          # put the lines behind the data

# Write the first and last values on the chart
first_year = by_year.index[0]
last_year = by_year.index[-1]
plt.text(first_year + 0.15, by_year.loc[first_year, "high"] + 1,
         str(round(by_year.loc[first_year, "percent"], 1)) + "%",
         fontsize=30, color="#D55E00", fontweight="bold")
plt.text(last_year - 0.4, by_year.loc[last_year, "high"] + 3,
         str(round(by_year.loc[last_year, "percent"], 1)) + "%",
         fontsize=30, color="#D55E00", fontweight="bold")
plt.tight_layout()
plt.savefig("poster_fig1_crt.png", dpi=300)
print("Saved poster_fig1_crt.ppython scripts/script02.pyng")