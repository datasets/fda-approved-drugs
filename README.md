Cocaine and methamphetamine are both approved prescription drugs in the United States. The US Food and Drug Administration now approves about 700 generic drugs a year, more than ten times as many as in 1990, when approvals collapsed amid a bribery scandal in its generic drug office. This dataset lists every product in Drugs@FDA, the FDA's database of approved drugs: 52,000 products with brand name, active ingredient, form, strength, company and whether it is still marketed, plus the number of applications first approved each year since 1985.

## What stands out

- **Generics took off, then levelled.** Generic applications (ANDAs) approved rose from 300 to 400 a year in the mid-1980s to more than 800 a year in 2017-2019, the peak being 832 in 2017. Since 2021 FDA has approved between about 620 and 750 a year. These counts run 1-3% below FDA's own annual totals, which count some applications more than once.
- **The 1989 scandal shows.** As FDA reviewers were found taking bribes from generic makers and the agency re-checked suspect applications, approvals fell from 359 in 1988 to 59 in 1990. They did not reach 1988's level again until 2004.
- **Generics dominate.** Of the 27,000 products in the database still marketed (prescription or over the counter), 77% are generics. Between them they use about 2,200 different active ingredients.
- **New drug applications are steady at about 100 a year.** These include new medicines but also new forms and combinations of old ones, so they are not the same as FDA's count of novel drugs (about 50 a year).

## Data

- `data/products.csv`: one row per product (each strength and form of each application): application number and type, brand name, active ingredient, form, strength, sponsor, marketing status, whether it is a reference drug for generics, and and the date of its earliest recorded approval.
- `data/approvals-by-year.csv`: applications first approved each year since 1985, by type: generic (ANDA), new drug (NDA) and biologic (BLA). The current year is incomplete.

## Method

Each application is counted once, in the year of its earliest original submission with status "approved" in Drugs@FDA; supplements (changes to an approved drug) and tentative approvals are not counted. For about 100 older applications Drugs@FDA records approved changes before that date, so for them the true first approval is earlier. Applications are classed by their current type (some biologics approved as NDAs became BLAs in 2020). Drugs@FDA includes most drugs approved since 1939; the yearly counts start in 1985, the first full year after the Hatch-Waxman Act set up today's generic approval route. Products stay in the database after they are discontinued, and 1,370 products have only tentative approval (approved in principle, not yet allowed on the market). 1,452 applications that appear in the submissions table are missing from the applications table; their approvals are counted under "type not recorded". Drugs@FDA leaves out vaccines, blood products and other products regulated by FDA's biologics centre, and over-the-counter products sold under a monograph, so the market shares above are shares of its records, not of all US medicines.

## Source and licence

US Food and Drug Administration, [Drugs@FDA data files](https://www.fda.gov/drugs/drug-approvals-and-databases/drugsfda-data-files) (`https://www.fda.gov/media/89850/download`), retrieved 12 December 2026 (file of 10 December 2026; checksum and file list in `archive/source.txt`).

Public domain (`US-PD`). FDA's [website policies](https://www.fda.gov/about-fda/about-website/website-policies): "Unless otherwise noted, the contents of the FDA website (www.fda.gov) — both text and graphics — are not copyrighted. They are in the public domain and may be republished, reprinted and otherwise used freely by anyone without the need to obtain permission from FDA." Credit, which FDA appreciates: U.S. Food and Drug Administration, Drugs@FDA.

## Upkeep

Living, updated weekly. FDA updates Drugs@FDA most weekdays; a GitHub Action (`.github/workflows/update.yml`) downloads it every Monday, rebuilds the CSVs with `scripts/build.py`, checks them against the published version and commits them.
