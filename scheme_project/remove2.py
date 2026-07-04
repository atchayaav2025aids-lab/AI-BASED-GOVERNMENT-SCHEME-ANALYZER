import pandas as pd
df = pd.read_excel("scheme.xlsx")
before = len(df)
df = df[~df["Scheme Name"].isin(["Atal Pension Yojana", "Beti Bachao Beti Padhao"])].reset_index(drop=True)
df.to_excel("scheme.xlsx", index=False)
print(f"Removed {before - len(df)} schemes. Total: {len(df)}")
