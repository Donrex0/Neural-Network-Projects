# Real-data collection and submission guide — Weeks 1–3

This package deliberately contains no fabricated evaluation rows. Empty templates are waiting for collected and annotated data. Results folders for Projects 1A, 2A and 3A are empty until the scripts are run on the final dataset.

## 1A — Sentiment audit (120 items)
- Collect customer-facing comments/reviews about Cameroonian products or services.
- A practical route is public comments on relevant public YouTube videos, using `tools/collect_youtube_comments.py` and the official YouTube Data API v3.
- Put at least 40 French, 40 English and 40 code-switched/Pidgin items in `WEEK_1/PROJECT_1A_SENTIMENT_AUDIT/data/real_reviews_template.csv`.
- Label each item positive, negative or neutral. A second person must independently label the same items.
- Record the source reference privately; do not publish raw comments or usernames.
- The model is a multilingual five-star sentiment model. The script maps 1–2 stars to negative, 3 to neutral, and 4–5 to positive. This is an explicit heuristic, not a native three-class classifier; discuss that limitation.

## 1B — Local service pipeline
- The existing case study is a proposed university admissions/student-affairs desk.
- The interview has not been conducted. Conduct the 20-minute interview before claiming interview findings.
- The 30 messages in `data/reconstructed_messages.csv` are constructed examples, not actual applicant messages. They may be retained as documented reconstructions if the interviewee confirms that the scenarios are representative.
- If the service is different, update the pipeline, category list and feasibility judgement from the actual interview.

## 2A — Code-switching preprocessing (500 comments)
- Collect 500 public Cameroonian comments from sources whose terms permit access, or use direct adult contributions with informed consent.
- You may reuse a relevant subset of the 1A collection, but state the overlap and what is new for Week 2.
- Fill `WEEK_2/PROJECT_2A_CODE_SWITCHING_PREPROCESSING/data/real_comments_template.csv`.
- Manually assign exactly one bucket: `mostly_french`, `mostly_english`, `mostly_pidgin`, or `mixed`.
- The script reports surface-word novelty, unknown subword-piece rate and fragmentation. Subword tokenizers can represent unseen words by splitting them; an unknown-piece rate of zero can be legitimate and must not be mistaken for proof of perfect language coverage.
- Preserve repeated characters in one cleaning condition because emphasis can carry meaning.

## 2B — Kamtok BPE tokeniser
- The existing script downloads the public English–Cameroon Pidgin parallel corpus from Hugging Face (28,159 pairs; CC BY 4.0; original source OPUS MT560).
- It deduplicates exact Pidgin sentences, uses a fixed seed and holds out 20% for evaluation.
- This corpus is useful, but the examples show a strong religious/translated-text domain. Do not claim it represents everyday spoken Kamtok. A fluent speaker must review spelling variants and tokenisation examples.
- Keep the attribution and license notice with any redistributed derivative.

## 3A — Mobile-money complaint triage (600 messages)
- The handbook permits collected or written messages. Prefer adult volunteer contributions or carefully documented reconstructions; do not request real account numbers, phone numbers, PINs, transaction references or screenshots.
- Obtain consent for direct contributions. If examples are reconstructed, label `source_type` as `documented_reconstruction` and state how they were constructed. Never call reconstructions real customer complaints.
- Use the six categories defined in `REPORT_TEMPLATE.md`.
- At least 100 messages must be independently labelled by a second annotator. The script refuses to report results without this.
- The split is fixed at 70/15/15 with seed 683. Test data is evaluated once. Use predictions only to suggest routing to a human.

## 3B — Job-advert scam detection (400 adverts)
- Preferred: collect current Cameroonian adverts from public, permitted sources. For legitimate adverts, verify the employer and vacancy on an official company/government careers page. For suspected scams, record the public warning/corroboration that supports the label. Ambiguous cases should be excluded rather than forced into a class.
- Do not harvest private WhatsApp/Facebook group content. Do not publish advert text, account names or individual model flags.
- The script can also use EMSCAD as an external research benchmark if the Cameroon collection is not ready. EMSCAD has 17,880 real ads from 2012–2014 (17,014 legitimate; 866 fraudulent), but it is neither current nor Cameroon-specific. Report it only as an external benchmark, not local validation.
- Label 0 means verified legitimate; label 1 means suspected scam under the written rule. A model flag is not proof of fraud.
- Independently double-label 80 adverts and report agreement. Use the model only to prioritise human review.

## Public comments and ethics
- Public visibility does not automatically grant permission to republish text. Keep the collected file local and private; publish aggregate counts and metrics, not identifiable comment text.
- The YouTube collector uses the official Data API and stores no usernames. You must supply your own API key and public video IDs, and check current platform/API terms before collection.
- Remove names, phone numbers, email addresses, account numbers, addresses and exact GPS at ingestion. Manually review for names that automated redaction cannot reliably detect.
- Never commit API keys, raw comments, private interview notes or identifiable records to GitHub.
- Do not collect from children or spaces where under-18s are the main participants.
