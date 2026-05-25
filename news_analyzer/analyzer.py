"""
NewsAnalyzer - Core analysis engine using spaCy
Covers: NER, POS Tagging, Similarity, Text Classification
"""

import spacy
from spacy import displacy
from collections import Counter, defaultdict
from typing import List, Dict, Tuple, Optional
import re


class NewsAnalyzer:
    """
    Core spaCy-powered news article analysis engine.
    Handles NER, POS tagging, similarity, keyword extraction,
    sentiment signals, and topic classification.
    """

    # Rule-based topic keywords for classification
    TOPIC_KEYWORDS = {
        "Politics":    ["government", "election", "president", "congress", "senate",
                        "minister", "parliament", "democrat", "republican", "policy", "vote"],
        "Technology":  ["ai", "artificial intelligence", "software", "startup", "tech",
                        "cybersecurity", "robot", "algorithm", "data", "cloud", "chip"],
        "Business":    ["stock", "market", "economy", "gdp", "revenue", "profit",
                        "acquisition", "merger", "investment", "inflation", "trade"],
        "Sports":      ["match", "tournament", "championship", "player", "coach",
                        "team", "goal", "score", "league", "athlete", "olympic"],
        "Health":      ["hospital", "vaccine", "disease", "doctor", "treatment",
                        "patient", "clinical", "drug", "pandemic", "mental health"],
        "Environment": ["climate", "carbon", "emission", "forest", "wildlife",
                        "pollution", "renewable", "biodiversity", "ocean", "drought"],
        "Science":     ["research", "study", "experiment", "discovery", "nasa",
                        "quantum", "biology", "physics", "genome", "fossil"],
    }

    # Simple sentiment word lists
    POSITIVE_WORDS = {
        "good", "great", "excellent", "positive", "success", "win", "growth",
        "improve", "breakthrough", "innovative", "strong", "benefit", "gain",
        "recover", "advance", "progress", "achieve", "lead", "thrive"
    }
    NEGATIVE_WORDS = {
        "bad", "crisis", "fail", "loss", "decline", "threat", "risk", "danger",
        "collapse", "attack", "war", "conflict", "problem", "concern", "fall",
        "crash", "scandal", "corruption", "suffer", "damage"
    }

    def __init__(self, model: str = "en_core_web_sm"):
        print(f"[NewsAnalyzer] Loading spaCy model: {model}")
        self.nlp = spacy.load(model)
        print("[NewsAnalyzer] Ready.\n")

    # ------------------------------------------------------------------ #
    #  Core Processing
    # ------------------------------------------------------------------ #

    def process(self, text: str) -> spacy.tokens.Doc:
        """Return a fully processed spaCy Doc."""
        return self.nlp(text)

    # ------------------------------------------------------------------ #
    #  1. Named Entity Recognition
    # ------------------------------------------------------------------ #

    def extract_entities(self, doc: spacy.tokens.Doc) -> Dict[str, List[str]]:
        """
        Extract and group named entities by label.
        Returns dict like {'PERSON': ['Elon Musk'], 'ORG': ['Tesla'], ...}
        """
        entities: Dict[str, List[str]] = defaultdict(list)
        for ent in doc.ents:
            clean = ent.text.strip()
            if clean and clean not in entities[ent.label_]:
                entities[ent.label_].append(clean)
        return dict(entities)

    def entity_frequency(self, doc: spacy.tokens.Doc) -> Dict[str, Counter]:
        """Count how often each entity appears, grouped by label."""
        freq: Dict[str, Counter] = defaultdict(Counter)
        for ent in doc.ents:
            freq[ent.label_][ent.text.strip()] += 1
        return dict(freq)

    def top_entities(self, doc: spacy.tokens.Doc, n: int = 5) -> List[Tuple[str, str, int]]:
        """
        Return top-N most frequent entities as (entity_text, label, count).
        Useful for finding the most talked-about subjects.
        """
        all_ents: Counter = Counter()
        label_map: Dict[str, str] = {}
        for ent in doc.ents:
            key = ent.text.strip()
            all_ents[key] += 1
            label_map[key] = ent.label_
        return [(text, label_map[text], count)
                for text, count in all_ents.most_common(n)]

    # ------------------------------------------------------------------ #
    #  2. POS Tagging & Linguistic Analysis
    # ------------------------------------------------------------------ #

    def pos_summary(self, doc: spacy.tokens.Doc) -> Dict[str, int]:
        """Count tokens per POS tag (excluding punctuation & spaces)."""
        counts: Counter = Counter()
        for token in doc:
            if not token.is_punct and not token.is_space:
                counts[token.pos_] += 1
        return dict(counts.most_common())

    def extract_keywords(self, doc: spacy.tokens.Doc, n: int = 10) -> List[Tuple[str, int]]:
        """
        Extract top-N keywords: nouns, proper nouns, and adjectives
        that are not stopwords, filtered by frequency.
        """
        target_pos = {"NOUN", "PROPN", "ADJ"}
        word_freq: Counter = Counter()
        for token in doc:
            if (token.pos_ in target_pos
                    and not token.is_stop
                    and not token.is_punct
                    and len(token.lemma_) > 2):
                word_freq[token.lemma_.lower()] += 1
        return word_freq.most_common(n)

    def extract_noun_phrases(self, doc: spacy.tokens.Doc) -> List[str]:
        """Extract meaningful noun chunks (multi-word concepts)."""
        seen = set()
        phrases = []
        for chunk in doc.noun_chunks:
            text = chunk.text.strip().lower()
            # Filter out very short or stopword-only chunks
            if len(text) > 3 and text not in seen and not chunk.root.is_stop:
                phrases.append(chunk.text.strip())
                seen.add(text)
        return phrases

    def verb_analysis(self, doc: spacy.tokens.Doc) -> List[Dict]:
        """
        Extract verbs with their subjects and objects — reveals
        who is doing what in the article.
        """
        actions = []
        for token in doc:
            if token.pos_ == "VERB" and not token.is_stop:
                subj = [c.text for c in token.children if c.dep_ in ("nsubj", "nsubjpass")]
                obj  = [c.text for c in token.children if c.dep_ in ("dobj", "pobj", "attr")]
                if subj or obj:
                    actions.append({
                        "verb":    token.lemma_,
                        "subject": subj,
                        "object":  obj,
                        "sent":    token.sent.text.strip()[:80] + "..."
                    })
        return actions[:10]  # top 10

    # ------------------------------------------------------------------ #
    #  3. Text Classification (Topic Detection)
    # ------------------------------------------------------------------ #

    def classify_topic(self, doc: spacy.tokens.Doc) -> Dict[str, float]:
        """
        Rule-based topic classifier using keyword matching + lemmatization.
        Returns each topic with a confidence score (0-1).
        """
        text_lower = doc.text.lower()
        lemmas = {token.lemma_.lower() for token in doc if not token.is_stop}
        scores: Dict[str, float] = {}

        for topic, keywords in self.TOPIC_KEYWORDS.items():
            hits = sum(
                1 for kw in keywords
                if kw in text_lower or kw in lemmas
            )
            scores[topic] = round(hits / len(keywords), 4)

        # Normalize to sum = 1
        total = sum(scores.values()) or 1
        return {t: round(s / total, 4) for t, s in
                sorted(scores.items(), key=lambda x: -x[1])}

    def primary_topic(self, doc: spacy.tokens.Doc) -> str:
        """Return the single most likely topic."""
        scores = self.classify_topic(doc)
        return max(scores, key=scores.get)

    # ------------------------------------------------------------------ #
    #  4. Sentiment Analysis (Lexicon-based)
    # ------------------------------------------------------------------ #

    def sentiment_analysis(self, doc: spacy.tokens.Doc) -> Dict:
        """
        Lexicon-based sentiment using positive/negative word sets.
        Returns overall label, score, and sentence-level breakdown.
        """
        pos_count = neg_count = 0
        sentence_sentiments = []

        for sent in doc.sents:
            s_pos = s_neg = 0
            for token in sent:
                lemma = token.lemma_.lower()
                if lemma in self.POSITIVE_WORDS:
                    s_pos += 1
                elif lemma in self.NEGATIVE_WORDS:
                    s_neg += 1

            pos_count += s_pos
            neg_count += s_neg

            if s_pos > s_neg:
                label = "POSITIVE"
            elif s_neg > s_pos:
                label = "NEGATIVE"
            else:
                label = "NEUTRAL"

            sentence_sentiments.append({
                "sentence":  sent.text.strip()[:100],
                "sentiment": label,
                "pos_hits":  s_pos,
                "neg_hits":  s_neg,
            })

        total = pos_count + neg_count or 1
        score = round((pos_count - neg_count) / total, 4)

        return {
            "overall":   "POSITIVE" if score > 0.1 else ("NEGATIVE" if score < -0.1 else "NEUTRAL"),
            "score":     score,
            "pos_words": pos_count,
            "neg_words": neg_count,
            "sentences": sentence_sentiments,
        }

    # ------------------------------------------------------------------ #
    #  5. Similarity (Vector-based)
    # ------------------------------------------------------------------ #

    def article_similarity(self, text1: str, text2: str) -> float:
        """
        Compute semantic similarity between two articles/texts.
        Score ranges from 0 (unrelated) to 1 (identical meaning).
        NOTE: Requires en_core_web_md or lg for meaningful vectors.
        """
        doc1 = self.nlp(text1)
        doc2 = self.nlp(text2)
        if not doc1.has_vector or not doc2.has_vector:
            return 0.0
        return round(doc1.similarity(doc2), 4)

    def find_most_similar(self, query: str, articles: List[Dict]) -> List[Dict]:
        """
        Given a query string, rank a list of article dicts by similarity.
        Each article dict must have a 'text' key.
        Returns articles sorted by similarity descending.
        """
        query_doc = self.nlp(query)
        results = []
        for article in articles:
            doc = self.nlp(article["text"][:500])  # use first 500 chars for speed
            sim = round(query_doc.similarity(doc), 4) if doc.has_vector else 0.0
            results.append({**article, "similarity": sim})
        return sorted(results, key=lambda x: -x["similarity"])

    # ------------------------------------------------------------------ #
    #  6. Full Article Report
    # ------------------------------------------------------------------ #

    def full_report(self, article: Dict) -> Dict:
        """
        Generate a complete analysis report for a single article.
        Input dict must have 'title' and 'text' keys.
        """
        text = f"{article.get('title', '')}. {article.get('text', '')}"
        doc  = self.process(text)

        return {
            "title":        article.get("title", "Untitled"),
            "word_count":   len([t for t in doc if not t.is_punct and not t.is_space]),
            "sentence_count": len(list(doc.sents)),
            "topic":        self.primary_topic(doc),
            "topic_scores": self.classify_topic(doc),
            "sentiment":    self.sentiment_analysis(doc),
            "entities":     self.extract_entities(doc),
            "top_entities": self.top_entities(doc),
            "keywords":     self.extract_keywords(doc),
            "noun_phrases": self.extract_noun_phrases(doc)[:10],
            "verb_actions": self.verb_analysis(doc),
            "pos_summary":  self.pos_summary(doc),
        }
