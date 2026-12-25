"""One question, asked before and after: how many people under 35 came about debt?"""
import sys

import pandas as pd

release = pd.read_csv("release.csv")
exact = ((release["age"] < 35) & (release["topic"] == "Debt")).sum()
print("before:", exact)

safer = pd.read_csv(sys.argv[1])
debt = safer[safer["topic"] == "Debt"]
low = debt["age"].str[:2].astype(int)
high = debt["age"].str[-2:].astype(int)
surely = (high < 35).sum()  # the whole band is under 35
maybe = ((low < 35) & (high >= 35)).sum()  # the band has 35 inside it: the table cannot say
print("after:  at least", surely, "and at most", surely + maybe, "in the records that are left")
