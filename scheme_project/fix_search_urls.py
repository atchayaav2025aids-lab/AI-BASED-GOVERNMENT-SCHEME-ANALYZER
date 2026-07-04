import pandas as pd

df = pd.read_excel("scheme.xlsx")

fixes = {
    "Atal Pension Yojana":                                     "https://www.myscheme.gov.in/search?q=Atal+Pension+Yojana",
    "Pradhan Mantri Matru Vandana Yojana":                     "https://www.myscheme.gov.in/search?q=Pradhan+Mantri+Matru+Vandana+Yojana",
    "Sukanya Samriddhi Yojana":                                "https://www.myscheme.gov.in/search?q=Sukanya+Samriddhi+Yojana",
    "Beti Bachao Beti Padhao":                                 "https://www.myscheme.gov.in/search?q=Beti+Bachao+Beti+Padhao",
    "PM Ujjwala Yojana":                                       "https://www.myscheme.gov.in/search?q=PM+Ujjwala+Yojana",
    "PM Ujjwala Yojana 2.0":                                   "https://www.myscheme.gov.in/search?q=PM+Ujjwala+Yojana",
    "Indira Gandhi National Widow Pension Scheme":             "https://www.myscheme.gov.in/search?q=Indira+Gandhi+National+Widow+Pension",
    "Mahila Shakti Kendra":                                    "https://www.myscheme.gov.in/search?q=Mahila+Shakti+Kendra",
    "Ujjwala Scheme (Women Safety)":                           "https://www.myscheme.gov.in/search?q=Ujjwala+Women+Safety",
    "Swadhar Greh Scheme":                                     "https://www.myscheme.gov.in/search?q=Swadhar+Greh",
    "Working Women Hostel Scheme":                             "https://www.myscheme.gov.in/search?q=Working+Women+Hostel",
    "Rashtriya Mahila Kosh":                                   "https://www.myscheme.gov.in/search?q=Rashtriya+Mahila+Kosh",
    "Nari Shakti Puraskar":                                    "https://www.myscheme.gov.in/search?q=Nari+Shakti+Puraskar",
    "PM Matru Vandana Yojana":                                 "https://www.myscheme.gov.in/search?q=Matru+Vandana+Yojana",
    "Janani Suraksha Yojana":                                  "https://www.myscheme.gov.in/search?q=Janani+Suraksha+Yojana",
    "Kishori Shakti Yojana":                                   "https://www.myscheme.gov.in/search?q=Kishori+Shakti+Yojana",
    "Sabla Scheme":                                            "https://www.myscheme.gov.in/search?q=Sabla+Scheme",
    "Mukhyamantri Rajshri Yojana Rajasthan":                   "https://www.myscheme.gov.in/search?q=Mukhyamantri+Rajshri+Yojana",
    "Kanyashree Prakalpa West Bengal":                         "https://www.myscheme.gov.in/search?q=Kanyashree+Prakalpa",
    "Ladli Laxmi Yojana Madhya Pradesh":                       "https://www.myscheme.gov.in/search?q=Ladli+Laxmi+Yojana",
    "Bhagyalakshmi Scheme Karnataka":                          "https://www.myscheme.gov.in/search?q=Bhagyalakshmi+Scheme",
    "Mukhyamantri Kanya Suraksha Yojana Bihar":                "https://www.myscheme.gov.in/search?q=Kanya+Suraksha+Yojana+Bihar",
    "Mazi Kanya Bhagyashree Maharashtra":                      "https://www.myscheme.gov.in/search?q=Mazi+Kanya+Bhagyashree",
    "Dhanalakshmi Scheme":                                     "https://www.myscheme.gov.in/search?q=Dhanalakshmi+Scheme",
    "Support to Training and Employment Programme for Women":  "https://www.myscheme.gov.in/search?q=STEP+Women+Employment",
    "Pradhan Mantri Mahila Shakti Kendra":                     "https://www.myscheme.gov.in/search?q=Mahila+Shakti+Kendra",
    "One Stop Centre Scheme":                                  "https://www.myscheme.gov.in/search?q=One+Stop+Centre+Scheme",
    "Mahila Samakhya Programme":                               "https://www.myscheme.gov.in/search?q=Mahila+Samakhya",
    "Rajiv Gandhi Scheme for Empowerment of Adolescent Girls": "https://www.myscheme.gov.in/search?q=Rajiv+Gandhi+Adolescent+Girls",
    "Nirbhaya Fund Scheme":                                    "https://www.myscheme.gov.in/search?q=Nirbhaya+Fund",
    "Pradhan Mantri Mahila Shakti Kendra 2.0":                 "https://www.myscheme.gov.in/search?q=Mahila+Shakti+Kendra",
    "Mukhyamantri Mahila Utkarsh Yojana Gujarat":              "https://www.myscheme.gov.in/search?q=Mahila+Utkarsh+Yojana+Gujarat",
    "Mukhyamantri Kanya Vivah Yojana MP":                      "https://www.myscheme.gov.in/search?q=Kanya+Vivah+Yojana+MP",
    "Widow Remarriage Scheme":                                 "https://www.myscheme.gov.in/search?q=Widow+Remarriage+Scheme",
    "Maternity Benefit Programme":                             "https://www.myscheme.gov.in/search?q=Maternity+Benefit+Programme",
    "Poorna Shakti Kendra Scheme":                             "https://www.myscheme.gov.in/search?q=Poorna+Shakti+Kendra",
    "Stree Swabhiman Initiative":                              "https://www.myscheme.gov.in/search?q=Stree+Swabhiman",
}

for name, url in fixes.items():
    df.loc[df["Scheme Name"] == name, "Website"] = url

df.to_excel("scheme.xlsx", index=False)
print(f"Done! Updated {len(fixes)} schemes.")
