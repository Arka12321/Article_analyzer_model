# 📰 News Article Analyzer — spaCy NLP Project

A comprehensive NLP pipeline for analyzing news articles using spaCy.
Covers NER, POS Tagging, Text Classification, Sentiment Analysis, and Semantic Similarity.

---

## 📁 Project Structure

```
news_analyzer/
├── analyzer.py            # Core NLP engine (spaCy)
├── reporter.py            # Terminal report formatter
├── pipeline.py            # Batch pipeline orchestrator  ← START HERE
├── cli.py                 # Interactive CLI for custom text
├── custom_ner_trainer.py  # Fine-tune NER with custom labels
├── data/
│   └── sample_articles.py # 6 sample news articles
├── outputs/               # Auto-created: JSON reports
└── requirements.txt
```

---

## 🚀 Setup

```bash
# 1. Activate your virtual environment
source /home/partha/Desktop/.venv/bin/activate

# 2. Install dependencies
pip install spacy

# 3. Download the spaCy model
python3 -m spacy download en_core_web_sm

# For similarity features (word vectors), use medium model:
# python3 -m spacy download en_core_web_md
```

---

## ▶️ Running the Project

### Full Pipeline (batch analysis of 6 articles)
```bash
python3 pipeline.py
```

### Interactive CLI (analyze your own text)
```bash
python3 cli.py
```

### Custom NER Training (fine-tune with domain labels)
```bash
python3 custom_ner_trainer.py
```

---

## 🔬 Features Covered

| Feature               | spaCy API Used              | File                  |
|-----------------------|-----------------------------|-----------------------|
| Named Entity Recog.   | `doc.ents`, `ent.label_`    | analyzer.py           |
| POS Tagging           | `token.pos_`, `token.dep_`  | analyzer.py           |
| Noun Phrase Chunking  | `doc.noun_chunks`           | analyzer.py           |
| Dependency Parsing    | `token.dep_`, `token.head`  | analyzer.py           |
| Lemmatization         | `token.lemma_`              | analyzer.py           |
| Text Classification   | Rule-based + lemma matching | analyzer.py           |
| Sentiment Analysis    | Lexicon-based scoring       | analyzer.py           |
| Semantic Similarity   | `doc.similarity()`          | analyzer.py           |
| Custom NER Training   | `Example`, `nlp.update()`   | custom_ner_trainer.py |
| Batch Processing      | Pipeline orchestration      | pipeline.py           |

---

## 💡 Upgrade: Use `en_core_web_md` for Better Similarity

The `en_core_web_sm` model has no word vectors, so similarity scores
will be 0. For meaningful similarity results:

```bash
python3 -m spacy download en_core_web_md
```

Then change `model="en_core_web_sm"` → `model="en_core_web_md"` in `pipeline.py`.

---

## 📊 Sample Output Topics

- Technology (AI/GPT article)
- Business (Federal Reserve article)
- Health (WHO virus article)
- Environment (Amazon deforestation)
- Sports (Cricket World Cup)
- Politics (US Climate Bill)
