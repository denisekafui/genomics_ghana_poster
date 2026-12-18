import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("pf8_clean.csv")

# Keep Upper East only
data = data[(data["Country"] == "Ghana") & (data["Admin level 1"] == "Upper East")].copy()
data["Study"] = data["Study"].str[:4]        # short code, for example 1168
data["Year"] = data["Year"].astype(int)

# Count the samples for each study (rows) in each year (columns)
table = pd.crosstab(data["Study"], data["Year"])

# Put the studies in order of the year they started
first_year = (table > 0).idxmax(axis=1)
table = table.loc[first_year.sort_values().index]
print(table)
print("Total samples:", table.values.sum())

# Hide the zeros so empty boxes stay white
shown = table.where(table > 0)

# Draw the grid
plt.rcParams["font.size"] = 26
plt.figure(figsize=(14, 6.5))
plt.imshow(shown.values, cmap="Greys", vmin=-500, vmax=2000, aspect="auto")

# Label the years and studies
plt.xticks(range(len(table.columns)), table.columns, rotation=45)
labels = []
for study in table.index:
    labels.append("Study " + study)
plt.yticks(range(len(table.index)), labels)

# Write the number of samples inside each filled box
for row in range(len(table.index)):
    for col in range(len(table.columns)):
        n = table.values[row, col]
        if n > 0:
            if n > 900:
                text_color = "white"
            else:
                text_color = "black"
            plt.text(col, row, str(n), ha="center", va="center",
                     fontsize=22, color=text_color)

# Make the chart cleaner
ax = plt.gca()
for side in ["top", "right", "left", "bottom"]:
    ax.spines[side].set_visible(False)

plt.title("Who sampled when: Upper East samples")
plt.tight_layout()
plt.savefig("poster_fig0_study_by_year.png", dpi=300)
print("Saved poster_fig0_study_by_year.png")