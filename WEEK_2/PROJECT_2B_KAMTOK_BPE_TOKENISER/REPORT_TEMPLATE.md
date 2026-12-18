# Project 2B — Kamtok BPE tokeniser study

## Language and orthography
This project studies Cameroonian Pidgin (Kamtok), using the `wes` language column. Describe the spelling convention agreed with a fluent speaker. Record common variants in `data/spelling_variants_template.csv`. The included code lowercases text but does not claim to resolve orthographic variation.

## Data provenance
Dataset: `michsethowusu/english-cameroon-pidgin_sentence-pairs_mt560`, English–Cameroon Pidgin parallel corpus, 28,159 rows reported on its dataset card, CC BY 4.0, original source OPUS MT560. State the exact number of unique Kamtok sentences retained and the train/held-out split printed by the script. Cite the dataset card and OPUS MT560. Do not claim all sentences are spontaneous social-media language.

## Method
Train byte-level BPE tokenisers at requested vocabulary sizes 1,000, 4,000 and 8,000 on the training portion. Compare with XLM-R (`xlm-roberta-base`) on the same held-out sentences. Actual BPE vocabulary size may be smaller than requested if the corpus does not contain enough distinct subword patterns.

Fertility = total subword tokens / total whitespace-delimited words. State the word-count convention and explain that punctuation handling affects the value.

## Results
Insert `results/fertility_comparison.csv`. Lower fertility means fewer subword pieces per word for this test corpus; it does not automatically mean better linguistic segmentation or better downstream model performance.

## Linguistic review
Ask a fluent Kamtok speaker to review the tokenisation examples and spelling-variant table. Discuss concrete forms where XLM-R splits familiar words more than the Kamtok-trained BPE, or where the trained BPE memorises frequent corpus phrases. Do not invent morphological explanations without speaker evidence.

## Limitations
Corpus domain and translationese; uneven spelling; limited speaker diversity; tokenizer fertility does not measure semantic quality; vocabulary-size requests may not be reached exactly; dataset licensing and attribution must be retained.

## Three tokenisation failure cases
Select three held-out Kamtok sentences after fluent-speaker review. For each, show the original word, BPE pieces at the three vocabulary sizes, XLM-R pieces, and the speaker's judgement of whether the segmentation is useful. Explain spelling variants and word formation only where the speaker confirms the interpretation.
