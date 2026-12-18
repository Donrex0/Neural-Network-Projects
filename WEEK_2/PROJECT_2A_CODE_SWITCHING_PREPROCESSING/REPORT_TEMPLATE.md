# Project 2A — Code-switching preprocessing report

## Data provenance
State whether the 500 comments came from permitted public sources or consenting adult contributors. Give counts by source and language bucket, collection dates and the basis for reuse. Remove identifiers immediately and keep raw text private.

## Language-bucket distribution
Report counts for mostly French, mostly English, mostly Pidgin and mixed. Explain how ambiguous comments were tagged.

## Cleaning pipeline
Show anonymised before/after examples for lowercasing, punctuation, repeated characters, emoji, URLs and phone numbers. Explain why one condition preserves emphasis.

## Tokenisation comparison
Compare whitespace, CamemBERT and XLM-R using surface-word novelty, unknown-piece rate and mean pieces per word. Explain that subword tokenisers can split unseen words into known pieces, so zero unknown pieces does not establish full language coverage.

## Difficult cases
Identify five tokens the pipeline handles poorly. Include three held-out examples, including at least one Pidgin or mixed-language item, and explain what was lost or fragmented.

## Limitations
Discuss source selection, small sample size, annotation subjectivity, dialect and spelling variation, and the domain of the collected comments.
