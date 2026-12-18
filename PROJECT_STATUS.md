# Project status and evidence audit

This repository contains all six required project folders (A and B for Weeks 1–3). It distinguishes completed computational work from work that cannot be completed without the specified evidence.

| Project | Current evidence | Honest status |
|---|---|---|
| Week 1A | YouTube comments include hotel/travel and general Cameroon discussion; no approved customer-review gold labels or required 40/40/40 language balance | Not complete. The comments cannot automatically be relabelled as customer reviews. |
| Week 1B | Pipeline design, interview protocol and blank interview record | Design prepared; actual worker interview not supplied. |
| Week 2A | 370 unique public YouTube comments; cleaning comparison; 270/100 train/held-out pilot; whitespace vocabulary size 2,396; preliminary language buckets | Pilot executed; handbook 500-comment target not met; language groups are not ground truth. |
| Week 2B | 10,000 English–Cameroon Pidgin parallel-corpus sentences (8,000 train/2,000 held-out); BPE models and fertility comparison | Computational experiment artifacts included. |
| Week 3A | Empty schema for six complaint classes | Not complete; required complaint dataset and labels are absent. |
| Week 3B | Empty Cameroon job-advert schema | Not complete; required adverts and review labels are absent. |

## YouTube data provenance and permitted interpretation

The 370 rows in `data/youtube_comments_cleaned_unique.csv` are genuine public YouTube comments collected using the YouTube API. Cleaning and deduplication do not make them synthetic. The text is anonymised. However, authenticity of the comments does not establish that they belong to a specific task domain. In particular, a general comment is not necessarily a customer review, mobile-money complaint, or job advert. The preliminary language screen must not be treated as human-verified labels.

## Re-running

Run `python RUN_ALL_AVAILABLE.py` from the repository root. This executes the available Week 2A pilot and checks the other project evidence. Week 2B model artifacts and its measured results are included.

## Integrity note

No synthetic sample messages, invented interviews, fake annotator identities, or fabricated evaluation scores are included. A project is marked incomplete where the handbook's required source data or human evidence is missing.
