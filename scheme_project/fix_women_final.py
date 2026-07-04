import pandas as pd

df = pd.read_excel("scheme.xlsx")

fixes = {
    "Mahila Shakti Kendra":                                    "https://socialjustice.gov.in",
    "Ujjwala Scheme (Women Safety)":                           "https://nhm.gov.in",
    "Swadhar Greh Scheme":                                     "https://socialjustice.gov.in",
    "Working Women Hostel Scheme":                             "https://labour.gov.in",
    "Rashtriya Mahila Kosh":                                   "https://socialjustice.gov.in",
    "Nari Shakti Puraskar":                                    "https://awards.gov.in",
    "Kishori Shakti Yojana":                                   "https://nhm.gov.in",
    "Sabla Scheme":                                            "https://nhm.gov.in",
    "Dhanalakshmi Scheme":                                     "https://socialjustice.gov.in",
    "Support to Training and Employment Programme for Women":  "https://labour.gov.in",
    "Pradhan Mantri Mahila Shakti Kendra":                     "https://socialjustice.gov.in",
    "One Stop Centre Scheme":                                  "https://socialjustice.gov.in",
    "Mahila Samakhya Programme":                               "https://samagra.education.gov.in",
    "Rajiv Gandhi Scheme for Empowerment of Adolescent Girls": "https://nhm.gov.in",
    "Nirbhaya Fund Scheme":                                    "https://socialjustice.gov.in",
    "Pradhan Mantri Mahila Shakti Kendra 2.0":                 "https://socialjustice.gov.in",
    "Poorna Shakti Kendra Scheme":                             "https://socialjustice.gov.in",
    "Bhagyalakshmi Scheme Karnataka":                          "https://karnatakaone.gov.in",
    "Mukhyamantri Kanya Suraksha Yojana Bihar":                "https://mahaonline.gov.in",
    "Mazi Kanya Bhagyashree Maharashtra":                      "https://mahaonline.gov.in",
    "Mukhyamantri Kanya Vivah Yojana MP":                      "https://mpwcdmis.gov.in",
}

for name, url in fixes.items():
    df.loc[df["Scheme Name"] == name, "Website"] = url

df.to_excel("scheme.xlsx", index=False)
print(f"Done! Updated {len(fixes)} schemes.")
