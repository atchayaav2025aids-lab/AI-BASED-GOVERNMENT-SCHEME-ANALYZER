import pandas as pd

df = pd.read_excel("scheme.xlsx")

# Remove private/corporate schemes
private = [
    "Vidyasaarathi Scholarship", "HDFC Educational Crisis Scholarship",
    "Sitaram Jindal Foundation Scholarship", "LIC Golden Jubilee Scholarship",
    "Tata Capital Pankh Scholarship", "Stree Shakti Package (SBI)",
    "Annapurna Scheme", "Dena Shakti Scheme", "Cent Kalyani Scheme",
    "Mahila Udyam Nidhi Scheme", "LIC Jeevan Anand"
]
df = df[~df["Scheme Name"].isin(private)].reset_index(drop=True)

# Fix specific website URLs
url_fixes = {
    "Swami Vivekananda Merit Cum Means Scholarship": "https://svmcm.wbhed.gov.in",
    "Oasis Scholarship West Bengal":                 "https://oasis.gov.in",
    "Mukhyamantri Medhavi Vidyarthi Yojana MP":      "https://scholarshipportal.mp.nic.in",
    "Rajasthan Ambedkar DBT Voucher Scheme":         "https://sje.rajasthan.gov.in",
    "Mukhyamantri Yuva Nestam Andhra Pradesh":       "https://yuvanestham.ap.gov.in",
    "Tamil Nadu Chief Minister Scholarship":         "https://www.tnscholarship.gov.in",
    "Pragyan Bharati Scholarship Assam":             "https://scholarships.gov.in",
    "Dr Ambedkar Medhavi Chatravrutti Yojana":       "https://scholarships.gov.in",
    "Ekalabya Scholarship Odisha":                   "https://scholarships.gov.in",
    "Mukhyamantri Protsahan Yojana Jharkhand":       "https://scholarships.gov.in",
    "PM Kisan Maandhan Yojana":                      "https://pmkmy.gov.in",
    "Pradhan Mantri Kisan Urja Suraksha Utthan Mahabhiyan": "https://pmkusum.mnre.gov.in",
    "National Mission for Sustainable Agriculture":  "https://nmsa.dac.gov.in",
    "Micro Irrigation Fund":                         "https://www.nabard.org",
    "Gramin Bhandaran Yojana":                       "https://www.nabard.org",
    "National Bamboo Mission":                       "https://nbm.nic.in",
    "Integrated Scheme for Agricultural Marketing":  "https://agmarknet.gov.in",
    "Sub Mission on Agricultural Mechanization":     "https://farmech.dac.gov.in",
    "Pradhan Mantri Formalisation of Micro Food Processing": "https://mofpi.gov.in",
    "National Medicinal Plants Board Scheme":        "https://nmpb.nic.in",
    "Mukhyamantri Rajshri Yojana Rajasthan":         "https://wcd.rajasthan.gov.in",
    "Kanyashree Prakalpa West Bengal":               "https://wbkanyashree.gov.in",
    "Ladli Laxmi Yojana Madhya Pradesh":             "https://ladlilaxmi.mp.gov.in",
    "Bhagyalakshmi Scheme Karnataka":                "https://wcd.kar.nic.in",
    "Mukhyamantri Kanya Suraksha Yojana Bihar":      "https://wdc.bih.nic.in",
    "Mazi Kanya Bhagyashree Maharashtra":            "https://womenchild.maharashtra.gov.in",
    "Dhanalakshmi Scheme":                           "https://wcd.nic.in",
    "Support to Training and Employment Programme for Women": "https://wcd.nic.in",
    "Pradhan Mantri Mahila Shakti Kendra":           "https://wcd.nic.in",
    "One Stop Centre Scheme":                        "https://wcd.nic.in",
    "Pradhan Mantri Daksh Yojana":                   "https://pmdaksh.dosje.gov.in",
    "National Action Plan for Drug Demand Reduction":"https://socialjustice.gov.in",
    "Accessible India Campaign":                     "https://accessibleindia.gov.in",
    "Pradhan Mantri Adarsh Gram Yojana":             "https://pmagy.gov.in",
    "Van Dhan Vikas Kendra":                         "https://trifed.tribal.gov.in",
    "PM CARES for Children":                         "https://pmcaresforchildren.in",
    "National Career Service Portal":                "https://www.ncs.gov.in",
    "Pradhan Mantri Laghu Vyapari Mandhan Yojana":   "https://maandhan.in",
    "Antyodaya Anna Yojana":                         "https://dfpd.gov.in",
    "National Social Defence Programme":             "https://socialjustice.gov.in",
    "Pradhan Mantri YUVA Yojana":                    "https://www.msde.gov.in",
    "SIDBI Make in India Soft Loan Fund":            "https://www.sidbi.in",
    "Credit Guarantee Fund Trust for Micro and Small": "https://www.cgtmse.in",
    "Atal Innovation Mission":                       "https://aim.gov.in",
    "National SC ST Hub":                            "https://www.scsthub.in",
    "Venture Capital Fund for Scheduled Castes":     "https://socialjustice.gov.in",
    "ASPIRE Scheme":                                 "https://www.msme.gov.in",
    "Pradhan Mantri Micro Units Development Refinance": "https://www.mudra.org.in",
    "Zero Defect Zero Effect Scheme":                "https://www.msme.gov.in",
    "Technology Upgradation Fund Scheme Textiles":   "https://tufs.gov.in",
}

for scheme_name, url in url_fixes.items():
    df.loc[df["Scheme Name"] == scheme_name, "Website"] = url

df.to_excel("scheme.xlsx", index=False)
print(f"Done! Total schemes: {len(df)}")
