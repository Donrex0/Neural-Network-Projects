# Project 1A — Sentiment audit

The runner requires at least 120 anonymised customer comments: 40 French, 40 English and 40 code-switched/Pidgin. Complete `data/real_reviews_template.csv`, assign gold labels, and have a second annotator independently label the same items. Record the source and reuse/consent basis privately.

The runner uses `nlptown/bert-base-multilingual-uncased-sentiment`, a five-star multilingual model. It maps 1–2 stars to negative, 3 to neutral and 4–5 to positive. This is a documented ordinal mapping, not a native three-class sentiment model. The model's language coverage and domain mismatch—especially for Cameroonian Pidgin—must be discussed.

Run: `python run_project.py`

Outputs: `results/metrics_by_language.csv`, `predictions.csv`, `misclassified_examples.csv`, optional `annotator_agreement.json`, and `run_metadata.json`. Do not publish raw comments.
