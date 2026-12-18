from pathlib import Path
import re, json
import pandas as pd
from datasets import load_dataset
from tokenizers import Tokenizer, models, trainers, pre_tokenizers, decoders, normalizers
from transformers import AutoTokenizer
ROOT=Path(__file__).parent; DATA=ROOT/'data'; OUT=ROOT/'results'; MODELS=ROOT/'models'
for p in [DATA,OUT,MODELS]: p.mkdir(exist_ok=True)
print('Downloading/loading public English-Cameroon Pidgin parallel corpus...')
ds=load_dataset('michsethowusu/english-cameroon-pidgin_sentence-pairs_mt560',split='train')
print('Dataset columns:',ds.column_names)
# Dataset card describes `wes` as the Kamtok/Pidgin text column.
col='wes' if 'wes' in ds.column_names else next((c for c in ds.column_names if 'wes' in c.lower() or 'pidgin' in c.lower()),None)
if col is None: raise ValueError(f'Cannot identify Kamtok column. Inspect dataset columns: {ds.column_names}')
texts=[]
for x in ds[col]:
 if isinstance(x,str) and len(x.strip())>0: texts.append(re.sub(r'\s+',' ',x.strip().lower()))
texts=list(dict.fromkeys(texts))
if len(texts)<2000: raise ValueError(f'Only {len(texts)} unique sentences available; handbook requires at least 2,000.')
# Use 2,000+ corpus, reserve 20% for held-out evaluation; deterministic ordering after shuffle.
import random
random.Random(683).shuffle(texts)
texts=texts[:min(len(texts),10000)]
split=int(len(texts)*0.8); train_texts=texts[:split]; test_texts=texts[split:]
(DATA/'kamtok_corpus_train.txt').write_text('\n'.join(train_texts),encoding='utf-8')
(DATA/'kamtok_corpus_test.txt').write_text('\n'.join(test_texts),encoding='utf-8')
print(f'Unique Kamtok sentences: {len(texts)}; train={len(train_texts)}, held-out={len(test_texts)}')
# Train BPE tokenizers using byte-level pre-tokenisation. Actual vocab may be below target if corpus is small.
metrics=[]
for size in [1000,4000,8000]:
 tok=Tokenizer(models.BPE(unk_token='[UNK]'))
 tok.normalizer=normalizers.Lowercase()
 tok.pre_tokenizer=pre_tokenizers.ByteLevel(add_prefix_space=True)
 tok.decoder=decoders.ByteLevel()
 trainer=trainers.BpeTrainer(vocab_size=size,min_frequency=2,special_tokens=['[UNK]','[PAD]','[BOS]','[EOS]'])
 tok.train_from_iterator(train_texts,trainer=trainer)
 model_path=MODELS/f'kamtok_bpe_{size}.json'; tok.save(str(model_path))
 metrics.append((f'kamtok_bpe_{size}',tok,len(tok.get_vocab())))
# Standard multilingual reference: XLM-R tokenizer.
xlmr=AutoTokenizer.from_pretrained('xlm-roberta-base')
rows=[]
def words(s): return [w for w in re.findall(r"[\w’'-]+",s,flags=re.UNICODE) if w]
for name,tok,vocab_size in metrics:
 token_count=word_count=0
 for s in test_texts:
  word_count+=len(words(s)); token_count+=len(tok.encode(s).ids)
 rows.append({'tokenizer':name,'requested_vocab_size':int(name.rsplit('_',1)[1]),'actual_vocab_size':vocab_size,'heldout_sentences':len(test_texts),'token_count':token_count,'word_count':word_count,'fertility_tokens_per_word':token_count/max(word_count,1)})
token_count=word_count=0
for s in test_texts:
 word_count+=len(words(s)); token_count+=len(xlmr.tokenize(s))
rows.append({'tokenizer':'xlm_roberta_base','requested_vocab_size':None,'actual_vocab_size':len(xlmr),'heldout_sentences':len(test_texts),'token_count':token_count,'word_count':word_count,'fertility_tokens_per_word':token_count/max(word_count,1)})
pd.DataFrame(rows).to_csv(OUT/'fertility_comparison.csv',index=False)
# Examples: inspect long tokenisations for a fluent speaker; no automatic grammar judgement.
ex=[]
for s in test_texts[:100]:
 for name,tok,_ in metrics:
  ids=tok.encode(s).tokens
  ex.append({'sentence':s,'tokenizer':name,'tokens':' | '.join(ids),'token_count':len(ids),'word_count':len(words(s))})
 ex.append({'sentence':s,'tokenizer':'xlm_roberta_base','tokens':' | '.join(xlmr.tokenize(s)),'token_count':len(xlmr.tokenize(s)),'word_count':len(words(s))})
pd.DataFrame(ex).to_csv(OUT/'tokenisation_examples_for_review.csv',index=False)
print(pd.DataFrame(rows).to_string(index=False))
print('Complete spelling_variants_template.csv and have a fluent speaker review examples.')
