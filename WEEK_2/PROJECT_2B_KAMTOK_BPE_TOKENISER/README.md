# Project 2B — BPE tokeniser study for Cameroonian Pidgin (Kamtok)

**Language selected:** Cameroonian Pidgin / Kamtok (code `wes`).

**Handbook target:** at least 2,000 sentences; train BPE vocabularies 1,000, 4,000 and 8,000; measure fertility (tokens per whitespace-delimited word); compare with a standard multilingual tokeniser; explain examples using Kamtok spelling/word formation. This script loads the Hugging Face dataset `michsethowusu/english-cameroon-pidgin_sentence-pairs_mt560` (28,159 parallel pairs, CC BY 4.0, derived from OPUS MT560) and extracts the `wes` side. Retain attribution to the dataset and original OPUS MT560 source.

The data is not bundled into this ZIP. The script downloads it when run. Inspect the downloaded corpus and obtain a fluent speaker's review of spelling variants and the 30-word-pair/nearest-neighbour judgements before making linguistic claims. A sentence-parallel religious/news domain may not represent everyday social Kamtok.

## Orthography policy
The script lowercases and trims whitespace but does not automatically convert words to a preferred spelling. Build/complete `data/spelling_variants_template.csv` with a Kamtok speaker. Never collapse distinct words merely because they look similar.
