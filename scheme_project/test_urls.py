import pandas as pd
import subprocess

df = pd.read_excel("scheme.xlsx")
results = []

for _, row in df.iterrows():
    url = str(row['Website']).strip()
    result = subprocess.run(
        ['curl', '-s', '-o', 'nul', '-w', '%{http_code}', '--max-time', '5', '-L', url],
        capture_output=True, text=True
    )
    code = result.stdout.strip()
    status = 'OK' if code in ['200', '301', '302'] else 'FAIL'
    results.append((status, code, row['Scheme Name'], url))
    print(f"{status}|{code}|{row['Scheme Name']}")

with open("url_results.txt", "w") as f:
    for r in results:
        f.write("|".join(r) + "\n")

print("\nDone!")
