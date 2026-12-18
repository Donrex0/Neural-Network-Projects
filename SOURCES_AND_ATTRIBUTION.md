# Sources and attribution

## Public YouTube comments

Comments were collected from public top-level YouTube comments through YouTube Data API v3. The delivered research file is the anonymised, deduplicated derivative `data/youtube_comments_cleaned_unique.csv` (370 records). The original raw collection is deliberately excluded from this package. Do not attempt to re-identify commenters or republish verbatim personal details.

## Kamtok parallel corpus

The tokenizer experiment uses the English–Cameroon Pidgin parallel corpus `michsethowusu/english-cameroon-pidgin_sentence-pairs_mt560`, with the `wes` column as the Pidgin text. The dataset card identifies the corpus as OPUS MT560 and states CC BY 4.0. Cite the Hugging Face dataset card and OPUS MT560 in any submitted report.

## External sources for project framing

- Cameroon Ministry of Public Service notice on fraudulent recruitment promises: https://www.minfopra.gov.cm/index.php?Itemid=101&catid=106&id=795%3Anotice-to-job-seekers-watch-out-for-scams&lang=en&option=com_content&view=article
- Eneo Cameroon recruitment fraud warning and statement that applications are free: https://eneocameroon.cm/index.php/en/component/content/article?Itemid=746&id=3393
- World Bank Global Findex Cameroon 2024 data dictionary includes questions on sending money to the wrong number and mobile-money access; it is survey data, not complaint text: https://microdata.worldbank.org/catalog/7880/data-dictionary/F1?file_name=Findex_Microdata_2025_updateCameroon

External framing sources do not substitute for the advert or complaint records required for model training.
