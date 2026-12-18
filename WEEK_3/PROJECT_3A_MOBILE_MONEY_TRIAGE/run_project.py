from pathlib import Path
import re, json
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import f1_score, classification_report, confusion_matrix, cohen_kappa_score

ROOT = Path(__file__).parent
DATA = ROOT / "data"
OUT = ROOT / "results"
OUT.mkdir(exist_ok=True)
DATA_FILE = DATA / "mobile_money_messages_template.csv"
if not DATA_FILE.exists():
    raise FileNotFoundError("Populate data/mobile_money_messages_template.csv with 600 labelled, anonymised messages.")
df = pd.read_csv(DATA_FILE).rename(columns={"message_anonymised": "message"})
required = {"id", "message", "category", "source_type", "consent_or_reconstruction_basis",
            "annotator_1", "annotator_2"}
missing = required - set(df.columns)
if missing:
    raise ValueError(f"Missing required columns: {sorted(missing)}")
df = df.dropna(subset=["message", "category"]).copy()
categories = {"failed_transfer", "wrong_number", "agent_misconduct",
              "pin_account_access", "network_outage", "general_enquiry"}
if set(df.category) != categories:
    raise ValueError(f"Expected all six categories; found {sorted(set(df.category))}")
if len(df) < 600:
    raise ValueError(f"Need at least 600 messages; found {len(df)}.")
if "annotator_1" in df and not (df.annotator_1.astype(str) == df.category.astype(str)).all():
    raise ValueError("annotator_1 must contain the primary independently assigned category labels.")

def redact(s):
    s = str(s)
    s = re.sub(r"\b[\w.%-]+@[\w.-]+\.[A-Za-z]{2,}\b", "<EMAIL>", s)
    s = re.sub(r"(?<!\w)(?:\+?\d[\d\s().-]{6,}\d)(?!\w)", "<PHONE_OR_ACCOUNT>", s)
    s = re.sub(r"https?://\S+|www\.\S+", "<URL>", s, flags=re.I)
    return s

df["message"] = df.message.map(redact)
df["normalised_for_duplicate_check"] = df.message.str.lower().str.replace(r"\s+", " ", regex=True).str.strip()
dup_n = int(df.normalised_for_duplicate_check.duplicated().sum())
if dup_n:
    print(f"Removing {dup_n} exact/normalised duplicate messages before splitting.")
    df = df.drop_duplicates("normalised_for_duplicate_check").copy()
if len(df) < 600:
    raise ValueError(f"Only {len(df)} unique messages remain; collect more than 600 before running.")

# Independent second labels are mandatory for at least 100 messages.
pair = df[df.annotator_2.fillna("").astype(str).str.strip() != ""].copy()
if len(pair) < 100:
    raise ValueError(f"Need at least 100 independently double-labelled messages; found {len(pair)}.")
agreement = {
    "n_double_labelled": int(len(pair)),
    "raw_agreement": float((pair.annotator_1 == pair.annotator_2).mean()),
    "cohen_kappa": float(cohen_kappa_score(pair.annotator_1, pair.annotator_2))
}
(OUT / "annotator_agreement.json").write_text(json.dumps(agreement, indent=2), encoding="utf-8")

X, y = df.message.astype(str), df.category.astype(str)
X_train, X_tmp, y_train, y_tmp = train_test_split(X, y, test_size=.30, random_state=683, stratify=y)
X_val, X_test, y_val, y_test = train_test_split(X_tmp, y_tmp, test_size=.50, random_state=683, stratify=y_tmp)
models = {
    "bow_naive_bayes": (CountVectorizer(ngram_range=(1, 2)), MultinomialNB()),
    "bow_logistic_regression": (CountVectorizer(ngram_range=(1, 2)), LogisticRegression(max_iter=2000, class_weight="balanced")),
    "tfidf_naive_bayes": (TfidfVectorizer(ngram_range=(1, 2)), MultinomialNB()),
    "tfidf_logistic_regression": (TfidfVectorizer(ngram_range=(1, 2)), LogisticRegression(max_iter=2000, class_weight="balanced"))
}
trained, scores = {}, []
for name, (vec, clf) in models.items():
    xt = vec.fit_transform(X_train)
    xv = vec.transform(X_val)
    clf.fit(xt, y_train)
    pred = clf.predict(xv)
    scores.append({"model": name, "validation_macro_f1": f1_score(y_val, pred, average="macro")})
    trained[name] = (vec, clf)
score_df = pd.DataFrame(scores).sort_values("validation_macro_f1", ascending=False)
score_df.to_csv(OUT / "validation_model_comparison.csv", index=False)
best = score_df.iloc[0].model
vec, clf = trained[best]
X_fit, y_fit = pd.concat([X_train, X_val]), pd.concat([y_train, y_val])
Xf = vec.fit_transform(X_fit)
clf.fit(Xf, y_fit)
pred = clf.predict(vec.transform(X_test))
report = classification_report(y_test, pred, output_dict=True, zero_division=0)
pd.DataFrame(report).transpose().to_csv(OUT / "test_classification_report.csv")
labels = sorted(categories)
cm = confusion_matrix(y_test, pred, labels=labels)
pd.DataFrame(cm, index=labels, columns=labels).to_csv(OUT / "test_confusion_matrix.csv")
fig, ax = plt.subplots(figsize=(9, 7))
im = ax.imshow(cm)
ax.set_xticks(range(len(labels)), labels, rotation=45, ha="right")
ax.set_yticks(range(len(labels)), labels)
ax.set_xlabel("Predicted")
ax.set_ylabel("Actual")
ax.set_title("Mobile money complaint triage — test confusion matrix")
fig.colorbar(im, ax=ax)
fig.tight_layout()
fig.savefig(OUT / "confusion_matrix.png", dpi=160)
plt.close(fig)

wrong = pd.DataFrame({"message": X_test.values, "actual": y_test.values, "predicted": pred})
wrong[wrong.actual != wrong.predicted].to_csv(OUT / "test_failure_cases.csv", index=False)

features = vec.get_feature_names_out()
rows = []
if hasattr(clf, "coef_"):
    weights = clf.coef_
elif hasattr(clf, "feature_log_prob_"):
    weights = clf.feature_log_prob_ - clf.feature_log_prob_.mean(axis=0, keepdims=True)
else:
    weights = None
if weights is not None:
    for i, cls in enumerate(clf.classes_):
        for j in weights[i].argsort()[-15:][::-1]:
            rows.append({"category": cls, "feature": features[j], "weight": float(weights[i][j])})
pd.DataFrame(rows).to_csv(OUT / "top_features_by_category.csv", index=False)

metadata = {
    "n_unique_messages": int(len(df)),
    "removed_duplicates": dup_n,
    "source_types": sorted(df.source_type.astype(str).unique().tolist()),
    "train_validation_test": [int(len(X_train)), int(len(X_val)), int(len(X_test))],
    "best_validation_model": best,
    "test_macro_f1": float(f1_score(y_test, pred, average="macro")),
    "annotation_agreement": agreement,
    "note": "Scores describe only the documented dataset and split; use the classifier to suggest human routing, not to make account decisions."
}
(OUT / "run_metadata.json").write_text(json.dumps(metadata, indent=2), encoding="utf-8")
print(score_df.to_string(index=False))
print("Selected:", best)
print("Test macro-F1:", metadata["test_macro_f1"])
print("Double-labelled items:", agreement["n_double_labelled"])
