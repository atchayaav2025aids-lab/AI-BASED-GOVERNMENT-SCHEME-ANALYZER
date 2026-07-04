import pandas as pd

df = pd.read_excel("scheme.xlsx")

fixes = {
    "Atal Pension Yojana":                                     "https://www.myscheme.gov.in/schemes/apy",
    "Pradhan Mantri Matru Vandana Yojana":                     "https://www.myscheme.gov.in/schemes/pmmvy",
    "Sukanya Samriddhi Yojana":                                "https://www.myscheme.gov.in/schemes/ssy",
    "Beti Bachao Beti Padhao":                                 "https://www.myscheme.gov.in/schemes/bbbp",
    "PM Ujjwala Yojana":                                       "https://www.myscheme.gov.in/schemes/pmuy",
    "PM Ujjwala Yojana 2.0":                                   "https://www.myscheme.gov.in/schemes/pmuy",
    "Indira Gandhi National Widow Pension Scheme":             "https://www.myscheme.gov.in/schemes/ignwps",
    "Mahila Shakti Kendra":                                    "https://www.myscheme.gov.in/schemes/msk",
    "Ujjwala Scheme (Women Safety)":                           "https://www.myscheme.gov.in/schemes/ujjwala",
    "Swadhar Greh Scheme":                                     "https://www.myscheme.gov.in/schemes/swadhar-greh",
    "Working Women Hostel Scheme":                             "https://www.myscheme.gov.in/schemes/wwh",
    "Rashtriya Mahila Kosh":                                   "https://www.myscheme.gov.in/schemes/rmk",
    "Nari Shakti Puraskar":                                    "https://www.myscheme.gov.in/schemes/nsp",
    "PM Matru Vandana Yojana":                                 "https://www.myscheme.gov.in/schemes/pmmvy",
    "Janani Suraksha Yojana":                                  "https://www.myscheme.gov.in/schemes/jsy",
    "Kishori Shakti Yojana":                                   "https://www.myscheme.gov.in/schemes/ksy",
    "Sabla Scheme":                                            "https://www.myscheme.gov.in/schemes/sabla",
    "Mukhyamantri Rajshri Yojana Rajasthan":                   "https://www.myscheme.gov.in/schemes/mmryr",
    "Kanyashree Prakalpa West Bengal":                         "https://www.myscheme.gov.in/schemes/kp",
    "Ladli Laxmi Yojana Madhya Pradesh":                       "https://www.myscheme.gov.in/schemes/lly",
    "Bhagyalakshmi Scheme Karnataka":                          "https://www.myscheme.gov.in/schemes/bls-kar",
    "Mukhyamantri Kanya Suraksha Yojana Bihar":                "https://www.myscheme.gov.in/schemes/mksy",
    "Mazi Kanya Bhagyashree Maharashtra":                      "https://www.myscheme.gov.in/schemes/mkbm",
    "Dhanalakshmi Scheme":                                     "https://www.myscheme.gov.in/schemes/dhanalakshmi",
    "Support to Training and Employment Programme for Women":  "https://www.myscheme.gov.in/schemes/step",
    "Pradhan Mantri Mahila Shakti Kendra":                     "https://www.myscheme.gov.in/schemes/pmmsk",
    "One Stop Centre Scheme":                                  "https://www.myscheme.gov.in/schemes/oscs",
    "Mahila Samakhya Programme":                               "https://www.myscheme.gov.in/schemes/msp",
    "Rajiv Gandhi Scheme for Empowerment of Adolescent Girls": "https://www.myscheme.gov.in/schemes/sabla",
    "Nirbhaya Fund Scheme":                                    "https://www.myscheme.gov.in/schemes/nirbhaya",
    "Pradhan Mantri Mahila Shakti Kendra 2.0":                 "https://www.myscheme.gov.in/schemes/pmmsk",
    "Mukhyamantri Mahila Utkarsh Yojana Gujarat":              "https://www.myscheme.gov.in/schemes/mmuyg",
    "Mukhyamantri Kanya Vivah Yojana MP":                      "https://www.myscheme.gov.in/schemes/mkvym",
    "Widow Remarriage Scheme":                                 "https://www.myscheme.gov.in/schemes/wrs",
    "Maternity Benefit Programme":                             "https://www.myscheme.gov.in/schemes/pmmvy",
    "Poorna Shakti Kendra Scheme":                             "https://www.myscheme.gov.in/schemes/psk",
    "Stree Swabhiman Initiative":                              "https://www.myscheme.gov.in/schemes/ssi",
}

for name, url in fixes.items():
    df.loc[df["Scheme Name"] == name, "Website"] = url

df.to_excel("scheme.xlsx", index=False)
print(f"Done! Updated {len(fixes)} schemes.")
