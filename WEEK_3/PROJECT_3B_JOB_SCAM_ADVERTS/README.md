# Project 3B — Job-advert scam detection

Preferred data: 400 current public Cameroonian job adverts, approximately balanced between verified legitimate and suspected scams. Use official employer/careers pages for legitimate adverts and documented public warnings/corroboration for suspected scams. Ambiguous cases should be excluded. Independently label 80 adverts.

If the Cameroon dataset is not ready, the runner downloads EMSCAD through KaggleHub. EMSCAD is a genuine research dataset of 17,880 historical adverts (2012–2014), but it is not Cameroon-specific or current. Results on EMSCAD are an external benchmark, not local validation. The report must state this limitation.

Run: `python run_project.py`

The classifier is a screening aid for human verification only. A model flag is not proof of fraud. Do not publish flagged adverts or identifying details.
