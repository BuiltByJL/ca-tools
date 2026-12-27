# Not added to the table

Checked on main at 2acb3ef8. No entry passed the exact check in time (over the budget, or shards that did not finish), so every entry stays SCREENED. An array over the budget is checked next in parts over several runs (long-check.yml), and enters as VERIFIED when it passes. Delete this file and start certificate-check.yml for this slug to try again.

## Upgrade request: `bharti-2026-12-thinned-codes-wide-exact`

Checked on main by the certificate workflow at 2acb3ef.

**Result: PASS.**

**1. array bd8fadc7cc916452** (stays SCREENED)

- plan: exact check with ca_crosscheck, about 1.75e+03 core-hours with the safety factor: over the budget of this request (20 shards of 5 hours on 4 threads per entry, 400 core-hours and 250 jobs for the whole request); the entry stays SCREENED
- over_budget: over the budget of this request; the entry stays SCREENED

**2. array 20a6e1700aa25592** (stays SCREENED)

- plan: exact check with ca_crosscheck, about 717 core-hours with the safety factor: over the budget of this request (20 shards of 5 hours on 4 threads per entry, 400 core-hours and 250 jobs for the whole request); the entry stays SCREENED
- over_budget: over the budget of this request; the entry stays SCREENED


## Upgrade request: `bharti-2026-12-thinned-codes-wide-exact`

Checked again on main against the table at this moment.

**Result: PASS.**

**1. array bd8fadc7cc916452** (stays SCREENED)

- array bd8fadc7cc916452d3eaede67176b2ebddbe0af3b276531480339f49718793e2: the SCREENED row CA(20252; 3, 5676, 14) entered 2026-12-27, credit Ashish Bharti, construction The words of 5 linear codes of length 5676 and dimension 3 over GF(16) with 2 symbols removed (cells with a removed symbol are free cells) and a patch of 4 rows; the free cells and the patch are chose
- retrieved from deposit https://zenodo.org/records/25620745/files/thinned-3way-wide.zip::CA_20252_3_5676_14.txt (table/EXTERNAL.csv)
- requested by Ashish Bharti
- over_budget: over the budget of this request; the entry stays SCREENED

**2. array 20a6e1700aa25592** (stays SCREENED)

- array 20a6e1700aa25592bf627174866d38dbef0d5afa768d84841cdf432d15da22c6: the SCREENED row CA(85060; 4, 518, 10) entered 2026-12-27, credit Ashish Bharti, construction The nonzero words of 6 linear codes of length 518 and dimension 4 over GF(11) with one symbol removed (zeros are free cells); the free cells are chosen by focused annealing so that the column sets dep
- retrieved from deposit https://zenodo.org/records/25620745/files/thinned-4way-wide.zip::CA_85060_4_518_10.txt (table/EXTERNAL.csv)
- requested by Ashish Bharti
- over_budget: over the budget of this request; the entry stays SCREENED


Nothing to enter: every entry stays SCREENED (see above).
