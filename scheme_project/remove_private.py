import pandas as pd
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
EXCEL_FILE = os.path.join(BASE_DIR, "scheme.xlsx")

remove = [
    "Vidyasaarathi Scholarship",
    "Sitaram Jindal Foundation Scholarship",
    "HDFC Educational Crisis Scholarship",
    "Tata Capital Pankh Scholarship",
    "LIC Golden Jubilee Scholarship",
    "LIC Jeevan Anand",
    "Stree Shakti Package (SBI)",
    "Dena Shakti Scheme",
    "Cent Kalyani Scheme",
    "Annapurna Scheme",
    "Mahila Udyam Nidhi Scheme",
]

df = pd.read_excel(EXCEL_FILE)
before = len(df)
df = df[~df["Scheme Name"].isin(remove)]
df.reset_index(drop=True, inplace=True)
df.to_excel(EXCEL_FILE, index=False)
print(f"Removed {before - len(df)} private schemes. Total now: {len(df)}")
