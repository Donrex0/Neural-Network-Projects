# Project 2A — Code-switching preprocessing

Complete `data/real_comments_template.csv` with at least 500 anonymised, permitted comments and manually assign one of four language buckets. The runner compares whitespace tokenisation, CamemBERT and XLM-R.

The output separates unseen surface-word rate from tokenizer unknown-piece rate and mean subword fragmentation. A subword tokenizer can split unseen words into known pieces, so an unknown-piece rate of zero is possible and does not prove perfect coverage.

Run: `python run_project.py`

Outputs include cleaning examples, OOV/fragmentation metrics by language bucket and unseen whitespace tokens. Preserve repeated-character information in at least one cleaning condition.
