import pandas as pd
import numpy as np
import statsmodels.formula.api as smf

data = pd.read_csv("pf8_clean.csv")

# Keep 2009 to 2019, and samples with a readable crt result
data = data[(data["Year"] >= 2009) & (data["Year"] <= 2019)]
data = data[data["crt_76[K]"] != "-"].copy()
data["carrier"] = data["crt_76[K]"].str.contains("T").astype(int)
data["years_since_2009"] = data["Year"] - 2009

# The three places to compare
upper_east = data[(data["Country"] == "Ghana") & (data["Admin level 1"] == "Upper East")]
gambia = data[data["Country"] == "Gambia"]
mali = data[data["Country"] == "Mali"]
places = [("Upper East", upper_east), ("Gambia", gambia), ("Mali", mali)]

for name, place in places:
    model = smf.logit("carrier ~ years_since_2009 + C(Study)", data=place).fit(disp=0)
    odds_ratio = np.exp(model.params["years_since_2009"])
    low, high = np.exp(model.conf_int().loc["years_since_2009"])
    print(name, "| samples:", len(place), "| odds ratio:", round(odds_ratio, 3),
          "| 95% CI:", round(low, 4), "to", round(high, 4))