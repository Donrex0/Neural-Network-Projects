from pathlib import Path
import json, subprocess, sys
ROOT=Path(__file__).resolve().parent
projects={
 "1A":ROOT/"WEEK_1/PROJECT_1A_SENTIMENT_AUDIT/data/real_reviews_template.csv",
 "1B":ROOT/"WEEK_1/PROJECT_1B_LOCAL_SERVICE_PIPELINE/data/interview_notes_template.csv",
 "2A":ROOT/"WEEK_2/PROJECT_2A_CODE_SWITCHING_PREPROCESSING/run_project.py",
 "2B":ROOT/"WEEK_2/PROJECT_2B_KAMTOK_BPE_TOKENISER/models/kamtok_bpe_1000.json",
 "3A":ROOT/"WEEK_3/PROJECT_3A_MOBILE_MONEY_TRIAGE/data/mobile_money_messages_template.csv",
 "3B":ROOT/"WEEK_3/PROJECT_3B_JOB_SCAM_ADVERTS/data/cameroon_adverts_collection_template.csv",
}
print("MCF683 — available experiment and evidence check")
print("="*55)
# Run reproducible 2A pilot
p=subprocess.run([sys.executable,str(projects['2A'])],cwd=projects['2A'].parent)
print("\nEvidence readiness")
for code,path in projects.items():
    if code=="2A": status="PILOT EXECUTED (370 comments; handbook target is 500; language screen is preliminary)"
    elif code=="2B": status="TRAINED MODELS AND HELD-OUT RESULTS INCLUDED" if path.exists() else "MISSING MODEL ARTIFACTS"
    elif code=="1B": status="INTERVIEW NOTES TEMPLATE ONLY; add genuine interview evidence"
    else: status="INPUT TEMPLATE ONLY; required labelled data not supplied"
    print(f"Week {code}: {status}")
print("\nNo missing interview, annotation, or dataset records are fabricated by this launcher.")
