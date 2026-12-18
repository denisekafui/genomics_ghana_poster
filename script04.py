import pandas as pd
import numpy as np
import statsmodels.formula.api as smf

data = pd.read_csv("pf8_clean.csv")
data = data[(data["Country"] == "Ghana") & (data["Admin level 1"] == "Upper East")]
data["years_since_2009"] = data["Year"] - 2009

markers = [
    ("crt K76T", "crt_76[K]", "T"),
    ("dhfr N51I", "dhfr_51[N]", "I"),
    ("dhfr C59R", "dhfr_59[C]", "R"),
    ("dhfr S108N", "dhfr_108[S]", "N"),
    ("mdr1 N86Y", "mdr1_86[N]", "Y"),
]

for name, column, letter in markers:
    table = data[data[column] != "-"].copy()
    table["carrier"] = table[column].str.contains(letter).astype(int)

    # First use all studies ("none" left out), then leave out each study in turn
    left_out_list = ["none"] + list(table["Study"].unique())
    for left_out in left_out_list:
        subset = table[table["Study"] != left_out]
        model = smf.logit("carrier ~ years_since_2009 + C(Study)", data=subset).fit(disp=0)
        odds_ratio = np.exp(model.params["years_since_2009"])
        print(name, "| left out:", left_out[:4], "| odds ratio per year:", round(odds_ratio, 2))