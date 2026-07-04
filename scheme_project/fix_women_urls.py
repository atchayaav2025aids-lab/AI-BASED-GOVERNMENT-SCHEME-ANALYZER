import pandas as pd

df = pd.read_excel("scheme.xlsx")

women_urls = {
    "Pradhan Mantri Matru Vandana Yojana":                    "https://pmmvy.wcd.gov.in",
    "Sukanya Samriddhi Yojana":                               "https://www.indiapost.gov.in/Financial/Pages/Content/Sukanya-Samridhi-Account.aspx",
    "Beti Bachao Beti Padhao":                                "https://wcd.nic.in/bbbp-schemes",
    "PM Ujjwala Yojana":                                      "https://pmuy.gov.in",
    "Indira Gandhi National Widow Pension Scheme":            "https://nsap.nic.in",
    "Mahila Shakti Kendra":                                   "https://wcd.nic.in/schemes/mahila-shakti-kendra",
    "Ujjwala Scheme (Women Safety)":                          "https://wcd.nic.in/schemes/ujjwala-combating-trafficking-and-rescuing-victims",
    "Swadhar Greh Scheme":                                    "https://wcd.nic.in/schemes/swadhar-greh",
    "Working Women Hostel Scheme":                            "https://wcd.nic.in/schemes/working-women-hostel",
    "Rashtriya Mahila Kosh":                                  "https://rmk.nic.in",
    "Nari Shakti Puraskar":                                   "https://wcd.nic.in/nari-shakti-puraskar",
    "PM Matru Vandana Yojana":                                "https://pmmvy.wcd.gov.in",
    "Janani Suraksha Yojana":                                 "https://nhm.gov.in/index1.php?lang=1&level=3&sublinkid=841&lid=309",
    "Kishori Shakti Yojana":                                  "https://wcd.nic.in/schemes/kishori-shakti-yojana",
    "Sabla Scheme":                                           "https://wcd.nic.in/schemes/rajiv-gandhi-scheme-empowerment-adolescent-girls-rgseag-sabla",
    "Mukhyamantri Rajshri Yojana Rajasthan":                  "https://wcd.rajasthan.gov.in",
    "Kanyashree Prakalpa West Bengal":                        "https://wbkanyashree.gov.in",
    "Ladli Laxmi Yojana Madhya Pradesh":                      "https://ladlilaxmi.mp.gov.in",
    "Bhagyalakshmi Scheme Karnataka":                         "https://wcd.kar.nic.in",
    "Mukhyamantri Kanya Suraksha Yojana Bihar":               "https://wdc.bih.nic.in",
    "Mazi Kanya Bhagyashree Maharashtra":                     "https://womenchild.maharashtra.gov.in",
    "Dhanalakshmi Scheme":                                    "https://wcd.nic.in/schemes/dhanalakshmi",
    "Support to Training and Employment Programme for Women": "https://wcd.nic.in/schemes/support-training-and-employment-programme-women-step",
    "Pradhan Mantri Mahila Shakti Kendra":                    "https://wcd.nic.in/schemes/pradhan-mantri-mahila-shakti-kendra",
    "One Stop Centre Scheme":                                 "https://wcd.nic.in/schemes/one-stop-centre-scheme",
    "Mahila Samakhya Programme":                              "https://wcd.nic.in/schemes/mahila-samakhya",
    "Rajiv Gandhi Scheme for Empowerment of Adolescent Girls":"https://wcd.nic.in/schemes/rajiv-gandhi-scheme-empowerment-adolescent-girls-rgseag-sabla",
    "Nirbhaya Fund Scheme":                                   "https://wcd.nic.in/nirbhaya-fund",
    "Pradhan Mantri Mahila Shakti Kendra 2.0":                "https://wcd.nic.in/schemes/pradhan-mantri-mahila-shakti-kendra",
    "Mukhyamantri Mahila Utkarsh Yojana Gujarat":             "https://sje.gujarat.gov.in",
    "Mukhyamantri Kanya Vivah Yojana MP":                     "https://vivah.samagra.gov.in",
    "Widow Remarriage Scheme":                                "https://socialjustice.gov.in",
    "Maternity Benefit Programme":                            "https://pmmvy.wcd.gov.in",
    "Poorna Shakti Kendra Scheme":                            "https://wcd.nic.in/schemes/poorna-shakti-kendra",
    "Stree Swabhiman Initiative":                             "https://csc.gov.in/streeswabhiman",
}

for name, url in women_urls.items():
    df.loc[df["Scheme Name"] == name, "Website"] = url

df.to_excel("scheme.xlsx", index=False)
print("Done! Women scheme URLs updated.")
