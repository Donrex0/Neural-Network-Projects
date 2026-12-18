from pathlib import Path
import pandas as pd
ROOT=Path(__file__).parent
DATA=ROOT/'data'/'interview_notes_template.csv'
OUT=ROOT/'results'; OUT.mkdir(exist_ok=True)
df=pd.read_csv(DATA).fillna('')
answered=df[df['response_notes'].astype(str).str.strip().ne('')]
summary={'questions_in_template':len(df),'answered_questions':len(answered),'completion_rate':round(len(answered)/max(len(df),1),3)}
if len(answered)==0:
    print('No interview evidence entered. Read INTERVIEW_PROTOCOL.md and complete data/interview_notes_template.csv after a real interview.')
    print('Pipeline design is in PIPELINE_DESIGN.md; no interview or findings are claimed.')
else:
    answered.to_csv(OUT/'interview_evidence.csv',index=False)
    pd.DataFrame([summary]).to_csv(OUT/'interview_completion.csv',index=False)
    print('Interview notes processed:',summary)
    print('Review interview_evidence.csv and map intake, language/normalisation, intent classification, and human escalation.')
