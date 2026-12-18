from pathlib import Path
import pandas as pd, numpy as np, re, json, warnings
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import precision_score,recall_score,confusion_matrix,classification_report,precision_recall_curve
import matplotlib.pyplot as plt
ROOT=Path(__file__).parent; DATA=ROOT/'data'; OUT=ROOT/'results'; OUT.mkdir(exist_ok=True)
local=DATA/'cameroon_adverts_collection_template.csv'; df=None
if local.exists() and local.stat().st_size>100:
 d=pd.read_csv(local)
 if len(d)>=400 and {'ad_text_anonymised_or_excerpt','label_legitimate_0_suspected_scam_1'}.issubset(d.columns):
  df=d.rename(columns={'ad_text_anonymised_or_excerpt':'text','label_legitimate_0_suspected_scam_1':'label'}).copy(); df['source_type']='cameroon_public_collection'
if df is None:
 raise RuntimeError('Provide at least 400 documented Cameroon job adverts in data/cameroon_adverts_collection_template.csv. Global EMSCAD data is not substituted for the Cameroon-specific handbook task.')
df=df.dropna(subset=['text','label']).copy(); df['label']=df.label.astype(int)
# If a second annotator's independent labels are supplied, report agreement.
if 'second_annotator_label' in df.columns:
 pair=df[df.second_annotator_label.notna()].copy()
 if len(pair):
  from sklearn.metrics import cohen_kappa_score
  (OUT/'annotator_agreement.json').write_text(json.dumps({'n_double_labelled':len(pair),'raw_agreement':float((pair.label.astype(int)==pair.second_annotator_label.astype(int)).mean()),'cohen_kappa':float(cohen_kappa_score(pair.label.astype(int),pair.second_annotator_label.astype(int)))},indent=2))
if set(df.label.unique())!={0,1}: raise ValueError('Need both labels 0=legitimate and 1=suspected scam')
# Conservative redaction of direct contact details before modelling.
def redact(s):
 s=str(s); s=re.sub(r'\b[\w.%-]+@[\w.-]+\.[A-Za-z]{2,}\b',' <EMAIL> ',s); s=re.sub(r'https?://\S+|www\.\S+',' <URL> ',s); s=re.sub(r'(?<!\w)(?:\+?\d[\d\s().-]{6,}\d)(?!\w)',' <PHONE_OR_NUMBER> ',s); return s
X=df.text.map(redact); y=df.label
Xtr,Xtmp,ytr,ytmp=train_test_split(X,y,test_size=.30,random_state=683,stratify=y)
Xv,Xte,yv,yte=train_test_split(Xtmp,ytmp,test_size=.50,random_state=683,stratify=ytmp)
vec=TfidfVectorizer(ngram_range=(1,2),min_df=2,max_features=50000,sublinear_tf=True)
Xtrv=vec.fit_transform(Xtr); Xvv=vec.transform(Xv)
clf=LogisticRegression(max_iter=2000,class_weight='balanced',solver='liblinear'); clf.fit(Xtrv,ytr)
proba=clf.predict_proba(Xvv)[:,list(clf.classes_).index(1)]
thresholds=[]
for th in [0.30,0.40,0.50,0.60,0.70,0.80,0.90]:
 pred=(proba>=th).astype(int); tn,fp,fn,tp=confusion_matrix(yv,pred,labels=[0,1]).ravel()
 thresholds.append({'threshold':th,'scam_precision':precision_score(yv,pred,zero_division=0),'scam_recall':recall_score(yv,pred,zero_division=0),'false_positive_rate':fp/max(fp+tn,1),'genuine_ads_wrongly_flagged':int(fp),'true_positive':int(tp),'false_negative':int(fn),'true_negative':int(tn)})
tdf=pd.DataFrame(thresholds); tdf.to_csv(OUT/'validation_threshold_tradeoff.csv',index=False)
# Choose highest precision threshold with recall >= 0.50; if none, choose max precision. This is a transparent coursework rule.
eligible=tdf[tdf.scam_recall>=0.50]
chosen=float((eligible.sort_values(['scam_precision','scam_recall'],ascending=False).iloc[0] if len(eligible) else tdf.sort_values('scam_precision',ascending=False).iloc[0]).threshold)
# Fit on train+validation and test once.
Xfit=pd.concat([Xtr,Xv]); yfit=pd.concat([ytr,yv]); Xfitv=vec.fit_transform(Xfit); clf.fit(Xfitv,yfit)
test_prob=clf.predict_proba(vec.transform(Xte))[:,list(clf.classes_).index(1)]; test_pred=(test_prob>=chosen).astype(int)
tn,fp,fn,tp=confusion_matrix(yte,test_pred,labels=[0,1]).ravel()
summary={'source_type':str(df.source_type.iloc[0]),'n':len(df),'test_n':len(yte),'threshold_selected_on_validation':chosen,'test_scam_precision':float(precision_score(yte,test_pred,zero_division=0)),'test_scam_recall':float(recall_score(yte,test_pred,zero_division=0)),'test_false_positive_rate':float(fp/max(fp+tn,1)),'test_genuine_ads_wrongly_flagged':int(fp),'test_true_negative':int(tn),'test_false_negative':int(fn),'test_true_positive':int(tp)}
(OUT/'test_summary.json').write_text(json.dumps(summary,indent=2)); pd.DataFrame(classification_report(yte,test_pred,output_dict=True,zero_division=0)).transpose().to_csv(OUT/'test_classification_report.csv')
# PR curve on validation.
prec,rec,ths=precision_recall_curve(yv,proba); plt.figure(figsize=(7,5)); plt.plot(rec,prec); plt.xlabel('Recall (scam class)'); plt.ylabel('Precision (scam class)'); plt.title('Validation precision-recall curve'); plt.tight_layout(); plt.savefig(OUT/'precision_recall_curve.png',dpi=160); plt.close()
# top weighted features are a bias-audit prompt, not proof of causal signals.
features=vec.get_feature_names_out(); coefs=clf.coef_[0]; top=np.argsort(coefs)[-30:][::-1]; bottom=np.argsort(coefs)[:30]
rows=[{'direction':'scam_associated','feature':features[i],'coefficient':float(coefs[i])} for i in top]+[{'direction':'legitimate_associated','feature':features[i],'coefficient':float(coefs[i])} for i in bottom]
pd.DataFrame(rows).to_csv(OUT/'top_features_bias_audit.csv',index=False)
print('Source:',summary['source_type']); print('Threshold table:\n',tdf.to_string(index=False)); print('Test summary:',json.dumps(summary,indent=2))
print('IMPORTANT: screening aid only. Do not publish flagged adverts or accuse named people.')
