import pandas as pd

df = pd.read_excel("scheme.xlsx")
df.loc[df["Scheme Name"] == "Atal Pension Yojana", "Website"] = "https://npscra.nsdl.co.in/scheme-details.php"
df.to_excel("scheme.xlsx", index=False)
print("Updated:", df[df["Scheme Name"] == "Atal Pension Yojana"]["Website"].values[0])
