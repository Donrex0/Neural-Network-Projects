# Project 3B — Scam job-advert detection

## Data provenance and scope
The included downloader obtains EMSCAD via KaggleHub: 17,880 English job adverts from 2012–2014, 866 labelled fraudulent. This is a genuine public research dataset but is not Cameroon-specific and is not current. If the Cameroon public collection template is populated with at least 400 records, the script uses that instead. State exact source, dates, number of adverts and labelling basis. Never include private group content without each contributor's consent.

## Labelling rule
Label 1 (suspected scam) only when the public advert has documented evidence such as an upfront recruitment/registration/payment demand, unverifiable organisation/contact, copied impersonation or a public warning with corroboration. Label 0 (legitimate) only when the employer and vacancy can be verified through an official company/recruitment source. Ambiguous cases should be excluded or separately reviewed rather than forced into a binary label. A model flag is not proof of fraud.

## Annotation
Have a second person independently label 80 adverts. Report raw agreement and Cohen's kappa. Resolve disagreements by revisiting the written rule, not by hiding disagreement.

## Model and threshold
TF-IDF unigrams/bigrams + logistic regression with class balancing. Thresholds are selected using validation data only. The script chooses the highest-precision threshold among those with at least 0.50 recall, then evaluates once on test. Report the threshold, precision, recall, false-positive rate and number of genuine adverts wrongly flagged.

## Results
Insert `results/validation_threshold_tradeoff.csv`, `results/test_summary.json`, `results/test_classification_report.csv` and `results/precision_recall_curve.png`.

## Bias audit
Inspect `results/top_features_bias_audit.csv`. Check whether the model relies on a company name, country/region, sector, language or generic words rather than evidence of scam structure. The EMSCAD corpus is English-only and 2012–2014, so transfer to current Cameroon adverts is uncertain.

## Recommendation to the NGO
Use any output only to prioritise human verification. Never automatically block an advert, publish flagged adverts, or label an individual/company a criminal. A false positive delays a genuine opportunity; state the measured false-positive rate in plain language. Verify employer identity and payment requests manually.

## Three failure cases
Add three anonymised test adverts (or excerpts permitted for reporting), their true labels, predicted labels, and reasons for failure. Do not reveal source account names or personal contact details.
