# Project 3A — Mobile-money complaint triage

Complete `data/real_or_reconstructed_template.csv` with at least 600 unique anonymised messages across the six categories. The handbook permits collected or written messages; state whether each record is a consented contribution or a documented reconstruction. Never include real PINs, account numbers, transaction references or phone numbers.

At least 100 items must be independently labelled by a second annotator. The runner refuses to evaluate if that requirement is not met. It uses a fixed 70/15/15 split (seed 683), compares four BoW/TF-IDF baselines and evaluates the selected model once on test.

Run: `python run_project.py`

Use predictions only to suggest human routing. Do not automate account actions or make financial decisions.
