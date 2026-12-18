import pandas as pd

# 1. Load the two files
samples = pd.read_csv("data/Pf8_samples.txt", sep="\t")
markers = pd.read_csv("data/Pf8_drug_resistance_marker_genotypes.tsv", sep="\t")

# 2. Keep samples that passed quality control
passed = samples["QC pass"].astype(str).str.lower() == "true"
samples = samples[passed]

# 3. Keep Ghana, Gambia and Mali
countries = ["Ghana", "Gambia", "Mali"]
samples = samples[samples["Country"].isin(countries)]

# 4. Add each sample's genetic results, matched by the Sample ID
data = samples.merge(markers, on="Sample")

# 5. Keep only the columns we need, and save
columns = ["Sample", "Country", "Admin level 1", "Year", "Study",
           "crt_76[K]", "dhfr_51[N]", "dhfr_59[C]", "dhfr_108[S]", "dhfr_164[I]",
           "dhps_540[K]", "dhps_581[A]", "mdr1_86[N]", "mdr1_1246[D]"]
data = data[columns]
data.to_csv("pf8_clean.csv", index=False)

print("Rows saved:", len(data))
print(data["Country"].value_counts())