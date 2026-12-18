import pandas as pd

data = pd.read_csv("pf8_clean.csv")
data = data[(data["Country"] == "Ghana") & (data["Admin level 1"] == "Upper East")]

# Each item: name, column name, letter of the mutation
rare = [
    ("dhfr I164L", "dhfr_164[I]", "L"),
    ("dhps K540E", "dhps_540[K]", "E"),
    ("dhps A581G", "dhps_581[A]", "G"),
    ("mdr1 D1246Y", "mdr1_1246[D]", "Y"),
]

for name, column, letter in rare:
    readable = data[data[column] != "-"]
    k = readable[column].str.contains(letter).sum()
    n = len(readable)
    print(name, ":", k, "of", n, "=", round(k / n * 100, 1), "%")