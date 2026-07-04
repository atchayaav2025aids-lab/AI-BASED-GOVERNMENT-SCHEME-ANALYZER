import pandas as pd

df = pd.read_excel("scheme.xlsx")

fixes = {
    "Atal Pension Yojana":                                     "https://en.wikipedia.org/wiki/Atal_Pension_Yojana",
    "Pradhan Mantri Matru Vandana Yojana":                     "https://en.wikipedia.org/wiki/Pradhan_Mantri_Matru_Vandana_Yojana",
    "Sukanya Samriddhi Yojana":                                "https://en.wikipedia.org/wiki/Sukanya_Samriddhi_Account",
    "Beti Bachao Beti Padhao":                                 "https://en.wikipedia.org/wiki/Beti_Bachao,_Beti_Padhao",
    "PM Ujjwala Yojana":                                       "https://en.wikipedia.org/wiki/Pradhan_Mantri_Ujjwala_Yojana",
    "PM Ujjwala Yojana 2.0":                                   "https://en.wikipedia.org/wiki/Pradhan_Mantri_Ujjwala_Yojana",
    "Indira Gandhi National Widow Pension Scheme":             "https://en.wikipedia.org/wiki/National_Social_Assistance_Programme",
    "Mahila Shakti Kendra":                                    "https://en.wikipedia.org/wiki/Mahila_Shakti_Kendra",
    "Ujjwala Scheme (Women Safety)":                           "https://en.wikipedia.org/wiki/Ujjwala_scheme",
    "Swadhar Greh Scheme":                                     "https://en.wikipedia.org/wiki/Swadhar_Greh",
    "Working Women Hostel Scheme":                             "https://en.wikipedia.org/wiki/Working_Women_Hostel",
    "Rashtriya Mahila Kosh":                                   "https://en.wikipedia.org/wiki/Rashtriya_Mahila_Kosh",
    "Nari Shakti Puraskar":                                    "https://en.wikipedia.org/wiki/Nari_Shakti_Puraskar",
    "PM Matru Vandana Yojana":                                 "https://en.wikipedia.org/wiki/Pradhan_Mantri_Matru_Vandana_Yojana",
    "Janani Suraksha Yojana":                                  "https://en.wikipedia.org/wiki/Janani_Suraksha_Yojana",
    "Kishori Shakti Yojana":                                   "https://en.wikipedia.org/wiki/Kishori_Shakti_Yojana",
    "Sabla Scheme":                                            "https://en.wikipedia.org/wiki/SABLA",
    "Mukhyamantri Rajshri Yojana Rajasthan":                   "https://en.wikipedia.org/wiki/Mukhyamantri_Rajshri_Yojana",
    "Kanyashree Prakalpa West Bengal":                         "https://en.wikipedia.org/wiki/Kanyashree_Prakalpa",
    "Ladli Laxmi Yojana Madhya Pradesh":                       "https://en.wikipedia.org/wiki/Ladli_Laxmi_Yojana",
    "Bhagyalakshmi Scheme Karnataka":                          "https://en.wikipedia.org/wiki/Bhagyalakshmi_scheme",
    "Mukhyamantri Kanya Suraksha Yojana Bihar":                "https://en.wikipedia.org/wiki/Mukhyamantri_Kanya_Suraksha_Yojana",
    "Mazi Kanya Bhagyashree Maharashtra":                      "https://en.wikipedia.org/wiki/Mazi_Kanya_Bhagyashree",
    "Dhanalakshmi Scheme":                                     "https://en.wikipedia.org/wiki/Dhanalakshmi_scheme",
    "Support to Training and Employment Programme for Women":  "https://en.wikipedia.org/wiki/Support_to_Training_and_Employment_Programme",
    "Pradhan Mantri Mahila Shakti Kendra":                     "https://en.wikipedia.org/wiki/Pradhan_Mantri_Mahila_Shakti_Kendra",
    "One Stop Centre Scheme":                                  "https://en.wikipedia.org/wiki/One_Stop_Centre_scheme",
    "Mahila Samakhya Programme":                               "https://en.wikipedia.org/wiki/Mahila_Samakhya",
    "Rajiv Gandhi Scheme for Empowerment of Adolescent Girls": "https://en.wikipedia.org/wiki/SABLA",
    "Nirbhaya Fund Scheme":                                    "https://en.wikipedia.org/wiki/Nirbhaya_fund",
    "Pradhan Mantri Mahila Shakti Kendra 2.0":                 "https://en.wikipedia.org/wiki/Pradhan_Mantri_Mahila_Shakti_Kendra",
    "Mukhyamantri Mahila Utkarsh Yojana Gujarat":              "https://en.wikipedia.org/wiki/Mukhyamantri_Mahila_Utkarsh_Yojana",
    "Mukhyamantri Kanya Vivah Yojana MP":                      "https://en.wikipedia.org/wiki/Mukhyamantri_Kanya_Vivah_Yojana",
    "Widow Remarriage Scheme":                                 "https://en.wikipedia.org/wiki/Widow_Remarriage_Act,_1856",
    "Maternity Benefit Programme":                             "https://en.wikipedia.org/wiki/Maternity_Benefit_Act,_1961",
    "Poorna Shakti Kendra Scheme":                             "https://en.wikipedia.org/wiki/Pradhan_Mantri_Mahila_Shakti_Kendra",
    "Stree Swabhiman Initiative":                              "https://en.wikipedia.org/wiki/Stree_Swabhiman",
}

for name, url in fixes.items():
    df.loc[df["Scheme Name"] == name, "Website"] = url

df.to_excel("scheme.xlsx", index=False)
print(f"Done! Updated {len(fixes)} schemes.")
