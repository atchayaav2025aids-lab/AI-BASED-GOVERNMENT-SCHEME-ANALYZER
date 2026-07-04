import pandas as pd

df = pd.read_excel("scheme.xlsx")
before = len(df)

remove = [
    "Deen Dayal Upadhyaya Grameen Kaushalya Yojana",
    "Kishore Vaigyanik Protsahan Yojana (KVPY)",
    "Swami Vivekananda Merit Cum Means Scholarship",
    "Mukhyamantri Medhavi Vidyarthi Yojana MP",
    "Tamil Nadu Chief Minister Scholarship"
]

df = df[~df["Scheme Name"].isin(remove)].reset_index(drop=True)
df.to_excel("scheme.xlsx", index=False)
print(f"Removed {before - len(df)} schemes. Total: {len(df)}")
