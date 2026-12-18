from pathlib import Path
import re, json
from collections import Counter
import pandas as pd
from sklearn.model_selection import train_test_split
ROOT=Path(__file__).parent; DATA=ROOT/'data'; OUT=ROOT/'results'; OUT.mkdir(exist_ok=True)
comments=DATA/'youtube_comments_cleaned_unique.csv'
screen=DATA/'language_screening_preliminary_NOT_GROUND_TRUTH.csv'
df=pd.read_csv(comments); sc=pd.read_csv(screen)
df=df.merge(sc[['id','preliminary_language_screen','screen_confidence']],on='id',how='left')
url=re.compile(r'https?://\S+|www\.\S+',re.I); phone=re.compile(r'(?<!\w)(?:\+?\d[\d\s().-]{6,}\d)(?!\w)'); rep=re.compile(r'(.)\1{2,}')
def clean(s,collapse=False):
 x=str(s).lower(); x=url.sub(' <URL> ',x); x=phone.sub(' <PHONE> ',x); x=re.sub(r'([!?.,])\1+',r'\1',x)
 if collapse: x=rep.sub(r'\1\1',x)
 x=re.sub(r'[^\w\s<>’\'-]',' ',x); return re.sub(r'\s+',' ',x).strip()
df['clean_preserve_emphasis']=df.text_anonymised.map(lambda x:clean(x,False))
df['clean_collapse_repeats']=df.text_anonymised.map(lambda x:clean(x,True))
df.to_csv(OUT/'cleaning_comparison_370_comment_pilot.csv',index=False)
def words(s): return re.findall(r"[\w’'-]+",str(s),flags=re.UNICODE)
# Deterministic held-out pilot. Language screen is explicitly not treated as gold labels.
train,held=train_test_split(df,test_size=0.27,random_state=683)
vocab=set(w for s in train.clean_collapse_repeats for w in words(s))
rows=[]
for bucket,g in held.groupby('preliminary_language_screen',dropna=False):
 ws=[w for s in g.clean_collapse_repeats for w in words(s)]
 rows.append({'screening_bucket':bucket,'heldout_comments':len(g),'word_tokens':len(ws),'surface_word_oov_rate':sum(w not in vocab for w in ws)/max(len(ws),1),'training_vocabulary_size':len(vocab)})
pd.DataFrame(rows).to_csv(OUT/'whitespace_oov_by_preliminary_screen.csv',index=False)
summary={'unique_comments':len(df),'heldout_comments':len(held),'training_comments':len(train),'training_vocabulary_size':len(vocab),'required_handbook_comments':500,'handbook_target_met':len(df)>=500,'language_labels_are_ground_truth':False,'transformer_comparison':'not run in this minimal environment; install requirements and use full-study mode after annotation'}
(OUT/'pilot_summary.json').write_text(json.dumps(summary,indent=2),encoding='utf-8')
print(json.dumps(summary,indent=2))
if len(df)<500: print('PILOT ONLY: 500-comment handbook target is not met.')
