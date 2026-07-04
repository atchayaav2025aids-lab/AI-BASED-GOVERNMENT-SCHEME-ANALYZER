import pandas as pd

df = pd.read_excel("scheme.xlsx")

fixes = {
    "Atal Pension Yojana":                                     "https://www.pfrda.org.in/index1.cshtml?lsid=712",
    "Pradhan Mantri Matru Vandana Yojana":                     "https://pmmvy.wcd.gov.in",
    "Sukanya Samriddhi Yojana":                                "https://www.nsiindia.gov.in/(S(razwsm45gxpjaa55ypbiqe45))/InternalPage.aspx?Id_Pk=89",
    "Beti Bachao Beti Padhao":                                 "https://wcd.nic.in/bbbp-schemes",
    "PM Ujjwala Yojana":                                       "https://pmuy.gov.in",
    "PM Ujjwala Yojana 2.0":                                   "https://pmuy.gov.in",
    "Indira Gandhi National Widow Pension Scheme":             "https://nsap.nic.in",
    "Mahila Shakti Kendra":                                    "https://wcd.nic.in",
    "Ujjwala Scheme (Women Safety)":                           "https://wcd.nic.in",
    "Swadhar Greh Scheme":                                     "https://wcd.nic.in",
    "Working Women Hostel Scheme":                             "https://wcd.nic.in",
    "Rashtriya Mahila Kosh":                                   "https://rmk.nic.in",
    "Nari Shakti Puraskar":                                    "https://wcd.nic.in",
    "PM Matru Vandana Yojana":                                 "https://pmmvy.wcd.gov.in",
    "Janani Suraksha Yojana":                                  "https://nhm.gov.in",
    "Kishori Shakti Yojana":                                   "https://wcd.nic.in",
    "Sabla Scheme":                                            "https://wcd.nic.in",
    "Mukhyamantri Rajshri Yojana Rajasthan":                   "https://wcd.rajasthan.gov.in",
    "Kanyashree Prakalpa West Bengal":                         "https://wbkanyashree.gov.in",
    "Ladli Laxmi Yojana Madhya Pradesh":                       "https://ladlilaxmi.mp.gov.in",
    "Bhagyalakshmi Scheme Karnataka":                          "https://wcd.kar.nic.in",
    "Mukhyamantri Kanya Suraksha Yojana Bihar":                "https://wdc.bih.nic.in",
    "Mazi Kanya Bhagyashree Maharashtra":                      "https://womenchild.maharashtra.gov.in",
    "Dhanalakshmi Scheme":                                     "https://wcd.nic.in",
    "Support to Training and Employment Programme for Women":  "https://wcd.nic.in",
    "Pradhan Mantri Mahila Shakti Kendra":                     "https://wcd.nic.in",
    "One Stop Centre Scheme":                                  "https://wcd.nic.in",
    "Mahila Samakhya Programme":                               "https://wcd.nic.in",
    "Rajiv Gandhi Scheme for Empowerment of Adolescent Girls": "https://wcd.nic.in",
    "Nirbhaya Fund Scheme":                                    "https://wcd.nic.in",
    "Pradhan Mantri Mahila Shakti Kendra 2.0":                 "https://wcd.nic.in",
    "Mukhyamantri Mahila Utkarsh Yojana Gujarat":              "https://sje.gujarat.gov.in",
    "Mukhyamantri Kanya Vivah Yojana MP":                      "https://mpvivahportal.nic.in",
    "Widow Remarriage Scheme":                                 "https://socialjustice.gov.in",
    "Maternity Benefit Programme":                             "https://pmmvy.wcd.gov.in",
    "Poorna Shakti Kendra Scheme":                             "https://wcd.nic.in",
    "Stree Swabhiman Initiative":                              "https://csc.gov.in",
}

for name, url in fixes.items():
    df.loc[df["Scheme Name"] == name, "Website"] = url

df.to_excel("scheme.xlsx", index=False)
print(f"Done! Updated {len(fixes)} schemes.")
