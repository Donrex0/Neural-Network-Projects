# MCF683 NLP Projects — Weeks 1 to 3

Clean repository for all six required coursework projects: Week 1A/1B, Week 2A/2B, and Week 3A/3B. It contains source code, project-specific input schemas, genuine collected data where available, trained Kamtok BPE models, and measured experiment outputs.

## Run available work

Use Python 3.10 or 3.11. Install the dependencies in `requirements.txt`, then run:

```powershell
python RUN_ALL_AVAILABLE.py
```

This executes the reproducible Week 2A pilot and reports the evidence state of all six projects. Week 2B model artifacts and held-out results are included. The other project scripts require their handbook-specified data and/or interview evidence.

## Data integrity

`data/youtube_comments_cleaned_unique.csv` contains 370 unique, anonymised public YouTube comments collected through the YouTube API. They are real comments, but not all are customer reviews or complaints. The 370-comment collection is below Week 2A's 500-comment target, and the associated language screen is preliminary rather than verified ground truth.

No demo datasets, synthetic examples, invented interviews, or fabricated annotation records are included. See `PROJECT_STATUS.md` for the exact completion state and `data/YOUTUBE_DATA_AUDIT.json` for source-data counts.
