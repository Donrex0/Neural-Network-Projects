# Project 2B data provenance and limitations

The runner downloads `michsethowusu/english-cameroon-pidgin_sentence-pairs_mt560` from Hugging Face. The dataset card identifies 28,159 English–Cameroon Pidgin (`wes`) sentence pairs, original source OPUS MT560, under CC BY 4.0.

The existing prepared corpus was deduplicated by exact sentence string and split deterministically. Inspect the downloaded data card and cite OPUS MT560 as required.

Important limitation: sample rows include religious/translated material and Bible references. This is not a balanced sample of everyday Kamtok, social media, market conversation or all regional varieties. The tokenizer's measured fertility therefore describes this corpus and held-out split only. Ask a fluent speaker to review spelling variants and tokenisation examples before making linguistic claims.
