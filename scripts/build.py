"""Download Drugs@FDA (FDA's database of approved drugs) and build data/*.csv.
Run: python3 scripts/build.py   (standard library only)"""
import csv, hashlib, io, urllib.request, zipfile
from collections import defaultdict

URL = "https://www.fda.gov/media/89850/download"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
FIRST_YEAR = 1985  # first full year after the Hatch-Waxman Act made generic (ANDA) approvals routine

raw = urllib.request.urlopen(urllib.request.Request(URL, headers={"User-Agent": UA}), timeout=300).read()
z = zipfile.ZipFile(io.BytesIO(raw))
name = next((n for n in z.namelist() if n.lower().startswith("dafdata")), None)
with open("archive/source.txt", "w") as f:
    f.write(f"url: {URL}\nbytes: {len(raw)}\nsha256: {hashlib.sha256(raw).hexdigest()}\nmembers: {', '.join(sorted(z.namelist()))}\n")

def table(name):
    with z.open(name) as f:
        return list(csv.DictReader(io.TextIOWrapper(f, encoding="cp1252", newline=""), delimiter="\t"))

apps = {r["ApplNo"]: r for r in table("Applications.txt")}
status_names = {r["MarketingStatusID"]: r["MarketingStatusDescription"] for r in table("MarketingStatus_Lookup.txt")}
status = {(r["ApplNo"], r["ProductNo"]): status_names[r["MarketingStatusID"]] for r in table("MarketingStatus.txt")}

# First approval of each application: the earliest original (ORIG) submission with status AP.
first = {}
for s in table("Submissions.txt"):
    if s["SubmissionType"] == "ORIG" and s["SubmissionStatus"] == "AP" and s["SubmissionStatusDate"]:
        d = s["SubmissionStatusDate"][:10]
        if s["ApplNo"] not in first or d < first[s["ApplNo"]]:
            first[s["ApplNo"]] = d

TYPES = {"NDA": "new drug (NDA)", "ANDA": "generic (ANDA)", "BLA": "biologic (BLA)"}
rows = []
for p in table("Products.txt"):
    a = apps.get(p["ApplNo"], {})
    rows.append({
        "application_number": p["ApplNo"], "application_type": TYPES.get(a.get("ApplType"), ""),
        "product_number": p["ProductNo"], "drug_name": " ".join(p["DrugName"].split()),
        "active_ingredient": " ".join(p["ActiveIngredient"].split()), "form": p["Form"].strip(),
        "strength": " ".join(p["Strength"].split()), "sponsor": " ".join(a.get("SponsorName", "").split()),
        "marketing_status": status.get((p["ApplNo"], p["ProductNo"]), ""),
        "reference_listed_drug": {"1": "true", "0": "false"}.get(p["ReferenceDrug"], ""),
        "earliest_recorded_approval": first.get(p["ApplNo"], ""),
    })
rows.sort(key=lambda r: (r["application_number"], r["product_number"]))
with open("data/products.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, list(rows[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(rows)

by_year = defaultdict(lambda: defaultdict(int))
for appl, d in first.items():
    by_year[int(d[:4])][apps.get(appl, {}).get("ApplType", "unknown")] += 1
last = max(by_year)
with open("data/approvals-by-year.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["year", "generic_anda", "new_drug_nda", "biologic_bla", "type_not_recorded", "total"])
    for y in range(FIRST_YEAR, last + 1):
        c = by_year[y]
        w.writerow([y, c["ANDA"], c["NDA"], c["BLA"], c["unknown"], sum(c.values())])
print(len(rows), "products;", len(first), "applications with a first approval; last", last)
