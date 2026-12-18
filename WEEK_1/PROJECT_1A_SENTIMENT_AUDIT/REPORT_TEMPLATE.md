# Project 1A — Sentiment audit report

## Problem and scope
State the local business/review context and the exact question being tested.

## Data provenance
State the source(s), collection dates, number of comments, language-group counts, consent or reuse basis, and identifiers removed. Keep source references privately. Do not republish identifiable comment text.

## Annotation
Define positive, negative and neutral. Report the second annotator's independent labels, raw agreement and Cohen's kappa. Explain disagreements.

## Model and mapping
Identify `nlptown/bert-base-multilingual-uncased-sentiment`. Explain the mapping: 1–2 stars = negative, 3 = neutral, 4–5 = positive. This is a five-star model converted to three classes, not a native three-class model.

## Results
Insert accuracy and macro-F1 separately for French, English and code-switched/Pidgin. Do not substitute a single overall score for the required breakdown.

## Error analysis
Group misclassifications by language and error type. Include three anonymised real failure cases and explain likely causes.

## Limitations and recommendation
Discuss sample size, source/domain bias, subjective labels, multilingual model coverage and the especially uncertain transfer to Cameroonian Pidgin. Make a clear recommendation to the business.
