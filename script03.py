import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("pf8_clean.csv")

# Keep Upper East only
data = data[(data["Country"] == "Ghana") & (data["Admin level 1"] == "Upper East")]

# Each item: name on the chart, column name, letter of the mutation
markers = [
    ("crt K76T", "crt_76[K]", "T"),
    ("dhfr N51I", "dhfr_51[N]", "I"),
    ("dhfr C59R", "dhfr_59[C]", "R"),
    ("dhfr S108N", "dhfr_108[S]", "N"),
]

names = []
percents = []
for name, column, letter in markers:
    readable = data[data[column] != "-"]
    percent = readable[column].str.contains(letter).mean() * 100
    names.append(name)
    percents.append(percent)
    print(name, round(percent, 1), "% of", len(readable), "samples")

# crt in orange, the three dhfr mutations in blue
colors = ["#D55E00", "#0072B2", "#0072B2", "#0072B2"]

plt.rcParams["font.size"] = 26
plt.figure(figsize=(14, 4.5))
plt.bar(names, percents, color=colors)

# Write the percentage above each bar
for i in range(len(names)):
    plt.text(i, percents[i] + 2, str(round(percents[i], 1)) + "%",
             ha="center", fontsize=28)

# Make the chart cleaner
ax = plt.gca()
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.grid(axis="y", color="#E5E7EB")
ax.set_axisbelow(True)

plt.ylim(0, 105)
plt.ylabel("Infections (%)")
plt.title("Resistance mutations, Upper East, 2009-2019")
plt.tight_layout()
plt.savefig("poster_fig2_markers.png", dpi=300)
print("Saved poster_fig2_markers.png")