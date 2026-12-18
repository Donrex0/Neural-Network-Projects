from pathlib import Path
import json
import pandas as pd
from sklearn.metrics import accuracy_score, f1_score, cohen_kappa_score
from transformers import pipeline

ROOT = Path(__file__).parent
DATA = ROOT / "data"
OUT = ROOT / "results"
OUT.mkdir(exist_ok=True)
DATA_FILE = DATA / "real_reviews_template.csv"
MODEL_ID = "nlptown/bert-base-multilingual-uncased-sentiment"

if not DATA_FILE.exists():
    raise FileNotFoundError("Populate data/real_reviews_template.csv with permitted, anonymised customer text.")
df = pd.read_csv(DATA_FILE)
required = {"id", "text_anonymised", "language_group", "gold_label", "source_type",
            "consent_recorded", "annotator_1", "annotator_2"}
missing = required - set(df.columns)
if missing:
    raise ValueError(f"Missing required columns: {sorted(missing)}")
df = df.dropna(subset=["text_anonymised", "language_group", "gold_label"]).copy()
if len(df) < 120:
    raise ValueError(f"Need at least 120 labelled items; found {len(df)}.")
allowed_groups = {"french", "english", "code_switched_pidgin"}
allowed_labels = {"positive", "negative", "neutral"}
if not set(df.language_group).issubset(allowed_groups):
    raise ValueError(f"language_group must use {sorted(allowed_groups)}")
if not set(df.gold_label).issubset(allowed_labels):
    raise ValueError(f"gold_label must use {sorted(allowed_labels)}")
counts = df.language_group.value_counts()
if any(counts.get(g, 0) < 40 for g in allowed_groups):
    raise ValueError("Need at least 40 items in each language group.")
if df.text_anonymised.duplicated().any():
    print("WARNING: exact duplicate text exists; inspect duplicates before accepting scores.")

print(f"Loading multilingual sentiment model: {MODEL_ID}")
sentiment = pipeline("sentiment-analysis", model=MODEL_ID, tokenizer=MODEL_ID)

def map_stars(label):
    # The model predicts 1–5 stars. This ordinal mapping is an explicit coursework rule.
    m = __import__("re").search(r"([1-5])", str(label))
    if not m:
        raise ValueError(f"Unexpected model label: {label}")
    stars = int(m.group(1))
    return "negative" if stars <= 2 else ("neutral" if stars == 3 else "positive")

outputs = sentiment(df.text_anonymised.astype(str).tolist(),
                    batch_size=16, truncation=True, max_length=256)
df["model_label_1_to_5_stars"] = [o["label"] for o in outputs]
df["model_score"] = [float(o["score"]) for o in outputs]
df["model_prediction"] = [map_stars(o["label"]) for o in outputs]
df.to_csv(OUT / "predictions.csv", index=False)

rows = []
for group, g in df.groupby("language_group"):
    rows.append({
        "language_group": group,
        "n": len(g),
        "accuracy": accuracy_score(g.gold_label, g.model_prediction),
        "macro_f1": f1_score(g.gold_label, g.model_prediction,
                             labels=["positive", "negative", "neutral"],
                             average="macro", zero_division=0)
    })
metrics = pd.DataFrame(rows)
metrics.to_csv(OUT / "metrics_by_language.csv", index=False)
df[df.gold_label != df.model_prediction].to_csv(OUT / "misclassified_examples.csv", index=False)

pair = df[df.annotator_2.fillna("").astype(str).str.strip() != ""]
if len(pair):
    agreement = {
        "n_double_labelled": int(len(pair)),
        "raw_agreement": float((pair.annotator_1 == pair.annotator_2).mean()),
        "cohen_kappa": float(cohen_kappa_score(pair.annotator_1, pair.annotator_2))
    }
    (OUT / "annotator_agreement.json").write_text(json.dumps(agreement, indent=2), encoding="utf-8")

(OUT / "run_metadata.json").write_text(json.dumps({
    "dataset_rows": int(len(df)),
    "model_id": MODEL_ID,
    "mapping": {"1-2 stars": "negative", "3 stars": "neutral", "4-5 stars": "positive"},
    "note": "This is an ordinal mapping of a five-star multilingual model to three sentiment classes. It is not a native three-class classifier."
}, indent=2), encoding="utf-8")

print(metrics.to_string(index=False))
print(f"Misclassified rows: {int((df.gold_label != df.model_prediction).sum())}")
print("Review run_metadata.json and the language-specific metrics before interpreting results.")
