import pandas as pd

df = pd.read_excel("scheme.xlsx")

# Strip whitespace from all text columns
df["Scheme Name"] = df["Scheme Name"].str.strip()

# Remove duplicate entry
df = df[df["Scheme Name"] != "Deen Dayal Upadhyaya Antyodaya Yojana"]

# Drop any remaining duplicates keeping first
df = df.drop_duplicates(subset="Scheme Name").reset_index(drop=True)

df.to_excel("scheme.xlsx", index=False)
print("Done! Total:", len(df))
