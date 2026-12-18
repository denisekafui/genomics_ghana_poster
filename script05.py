import pandas as pd
import matplotlib.pyplot as plt
import statsmodels.formula.api as smf

data = pd.read_csv("pf8_clean.csv")
data = data[(data["Country"] == "Ghana") & (data["Admin level 1"] == "Upper East")]
data = data[data["crt_76[K]"] != "-"].copy()
data["Year"] = data["Year"].astype(int)
data["carrier"] = data["crt_76[K]"].str.contains("T").astype(int)
data["years_since_2009"] = data["Year"] - 2009

# What really happened: the percentage of carriers in each year
observed = data.groupby("Year")["carrier"].mean() * 100

# Step 1: train the trend model using 2009 to 2016 only
train = data[data["Year"] <= 2016]
model = smf.logit("carrier ~ years_since_2009", data=train).fit(disp=0)

# Step 2: forecast 2017, 2018 and 2019
test_years = [2017, 2018, 2019]
forecast = []
for year in test_years:
    new_row = pd.DataFrame({"years_since_2009": [year - 2009]})
    forecast.append(model.predict(new_row).iloc[0] * 100)

# Step 3: the simple baseline: "next years look like 2016"
baseline = observed.loc[2016]

# Step 4: how far off was each guess?
model_errors = []
baseline_errors = []
for i in range(3):
    year = test_years[i]
    model_errors.append(abs(forecast[i] - observed.loc[year]))
    baseline_errors.append(abs(baseline - observed.loc[year]))
print("Average error, trend model:", round(sum(model_errors) / 3, 2), "percentage points")
print("Average error, baseline:   ", round(sum(baseline_errors) / 3, 2), "percentage points")

# Draw the chart, zoomed in on 2016 to 2019
plt.rcParams["font.size"] = 24
plt.figure(figsize=(14, 5.2))

# What really happened, from the last training year (2016) to 2019
years_shown = [2016, 2017, 2018, 2019]
observed_shown = []
for year in years_shown:
    observed_shown.append(observed.loc[year])

plt.plot(years_shown, observed_shown, marker="o", markersize=14, linewidth=5,
         color="#D55E00", label="What happened")
plt.plot(test_years, forecast, marker="D", markersize=16, linestyle="--",
         linewidth=4, color="#0072B2", label="Trend model forecast")
plt.plot(test_years, [baseline] * 3, marker="s", markersize=14, linestyle=":",
         linewidth=4, color="#6B7280", label="Baseline (same as 2016)")

# Mark where the test years begin
plt.axvline(2016.5, color="#6B7280", linestyle="--", linewidth=2)
plt.text(2016.55, 6.2, "Years the model never saw", fontsize=20)

# Make the chart cleaner
ax = plt.gca()
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.grid(axis="y", color="#E5E7EB")
ax.set_axisbelow(True)

plt.xticks(years_shown)
plt.xlim(2015.8, 2019.2)
plt.ylim(0, 7)
plt.xlabel("Year")
plt.ylabel("Carriers (%)")
plt.title("Forecast test, 2017-2019", pad=45)
plt.legend(fontsize=16, loc="lower center", bbox_to_anchor=(0.5, 1.01),
           ncol=3, frameon=False)
plt.tight_layout(rect=[0, 0, 1, 0.90])
plt.savefig("poster_fig4_forecast.png", dpi=300)
print("Saved poster_fig4_forecast.png")