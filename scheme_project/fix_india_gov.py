import pandas as pd

df = pd.read_excel("scheme.xlsx")

fixes = {
    "Atal Pension Yojana":                                     "https://www.india.gov.in/spotlight/atal-pension-yojana",
    "Pradhan Mantri Matru Vandana Yojana":                     "https://www.india.gov.in/spotlight/pradhan-mantri-matru-vandana-yojana",
    "Sukanya Samriddhi Yojana":                                "https://www.india.gov.in/spotlight/sukanya-samriddhi-yojana",
    "Beti Bachao Beti Padhao":                                 "https://www.india.gov.in/spotlight/beti-bachao-beti-padhao",
    "PM Ujjwala Yojana":                                       "https://www.india.gov.in/spotlight/pradhan-mantri-ujjwala-yojana",
    "PM Ujjwala Yojana 2.0":                                   "https://www.india.gov.in/spotlight/pradhan-mantri-ujjwala-yojana",
    "Indira Gandhi National Widow Pension Scheme":             "https://www.india.gov.in/indira-gandhi-national-widow-pension-scheme",
    "Mahila Shakti Kendra":                                    "https://www.india.gov.in/mahila-shakti-kendra",
    "Ujjwala Scheme (Women Safety)":                           "https://www.india.gov.in/ujjwala-scheme",
    "Swadhar Greh Scheme":                                     "https://www.india.gov.in/swadhar-greh",
    "Working Women Hostel Scheme":                             "https://www.india.gov.in/working-women-hostel",
    "Rashtriya Mahila Kosh":                                   "https://www.india.gov.in/rashtriya-mahila-kosh",
    "Nari Shakti Puraskar":                                    "https://www.india.gov.in/nari-shakti-puraskar",
    "PM Matru Vandana Yojana":                                 "https://www.india.gov.in/spotlight/pradhan-mantri-matru-vandana-yojana",
    "Janani Suraksha Yojana":                                  "https://www.india.gov.in/janani-suraksha-yojana",
    "Kishori Shakti Yojana":                                   "https://www.india.gov.in/kishori-shakti-yojana",
    "Sabla Scheme":                                            "https://www.india.gov.in/sabla-scheme",
    "Mukhyamantri Rajshri Yojana Rajasthan":                   "https://www.india.gov.in/mukhyamantri-rajshri-yojana",
    "Kanyashree Prakalpa West Bengal":                         "https://www.india.gov.in/kanyashree-prakalpa",
    "Ladli Laxmi Yojana Madhya Pradesh":                       "https://www.india.gov.in/ladli-laxmi-yojana",
    "Bhagyalakshmi Scheme Karnataka":                          "https://www.india.gov.in/bhagyalakshmi-scheme",
    "Mukhyamantri Kanya Suraksha Yojana Bihar":                "https://www.india.gov.in/mukhyamantri-kanya-suraksha-yojana",
    "Mazi Kanya Bhagyashree Maharashtra":                      "https://www.india.gov.in/mazi-kanya-bhagyashree",
    "Dhanalakshmi Scheme":                                     "https://www.india.gov.in/dhanalakshmi-scheme",
    "Support to Training and Employment Programme for Women":  "https://www.india.gov.in/support-training-employment-programme-women",
    "Pradhan Mantri Mahila Shakti Kendra":                     "https://www.india.gov.in/pradhan-mantri-mahila-shakti-kendra",
    "One Stop Centre Scheme":                                  "https://www.india.gov.in/one-stop-centre-scheme",
    "Mahila Samakhya Programme":                               "https://www.india.gov.in/mahila-samakhya-programme",
    "Rajiv Gandhi Scheme for Empowerment of Adolescent Girls": "https://www.india.gov.in/rajiv-gandhi-scheme-empowerment-adolescent-girls",
    "Nirbhaya Fund Scheme":                                    "https://www.india.gov.in/nirbhaya-fund",
    "Pradhan Mantri Mahila Shakti Kendra 2.0":                 "https://www.india.gov.in/pradhan-mantri-mahila-shakti-kendra",
    "Mukhyamantri Mahila Utkarsh Yojana Gujarat":              "https://www.india.gov.in/mukhyamantri-mahila-utkarsh-yojana",
    "Mukhyamantri Kanya Vivah Yojana MP":                      "https://www.india.gov.in/mukhyamantri-kanya-vivah-yojana",
    "Widow Remarriage Scheme":                                 "https://www.india.gov.in/widow-remarriage-scheme",
    "Maternity Benefit Programme":                             "https://www.india.gov.in/maternity-benefit-programme",
    "Poorna Shakti Kendra Scheme":                             "https://www.india.gov.in/poorna-shakti-kendra",
    "Stree Swabhiman Initiative":                              "https://www.india.gov.in/stree-swabhiman-initiative",
}

for name, url in fixes.items():
    df.loc[df["Scheme Name"] == name, "Website"] = url

df.to_excel("scheme.xlsx", index=False)
print(f"Done! Updated {len(fixes)} schemes.")
