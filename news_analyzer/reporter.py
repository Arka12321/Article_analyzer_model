"""
ReportPrinter - Formats and displays NewsAnalyzer reports in the terminal.
Also supports saving reports to JSON.
"""

import json
from typing import Dict, List
from datetime import datetime


class ReportPrinter:
    """Pretty-prints analysis reports to terminal with color support."""

    COLORS = {
        "header":  "\033[1;36m",   # Bold Cyan
        "title":   "\033[1;33m",   # Bold Yellow
        "section": "\033[1;32m",   # Bold Green
        "value":   "\033[0;37m",   # White
        "pos":     "\033[0;32m",   # Green
        "neg":     "\033[0;31m",   # Red
        "neu":     "\033[0;34m",   # Blue
        "reset":   "\033[0m",
    }

    ENTITY_LABELS = {
        "PERSON":   "👤 Person",
        "ORG":      "🏢 Organization",
        "GPE":      "🌍 Location",
        "LOC":      "📍 Place",
        "DATE":     "📅 Date",
        "MONEY":    "💰 Money",
        "PRODUCT":  "📦 Product",
        "EVENT":    "🎪 Event",
        "LAW":      "⚖️  Law",
        "NORP":     "🏳️  Group/Nationality",
        "PERCENT":  "📊 Percent",
        "CARDINAL": "🔢 Number",
    }

    def c(self, color: str, text: str) -> str:
        return f"{self.COLORS.get(color, '')}{text}{self.COLORS['reset']}"

    def divider(self, char="─", width=70):
        print(self.c("header", char * width))

    def section(self, title: str):
        print(f"\n{self.c('section', f'▶  {title}')}")
        print(self.c("header", "─" * 50))

    # ------------------------------------------------------------------ #

    def print_report(self, report: Dict, article_meta: Dict = None):
        self.divider("═")
        print(self.c("title", f"  📰  {report['title']}"))
        if article_meta:
            print(self.c("value",
                f"  Source: {article_meta.get('source','?')}  |  "
                f"Date: {article_meta.get('date','?')}"))
        self.divider("═")

        # --- Stats ---
        self.section("Article Statistics")
        print(f"  Words:      {self.c('value', str(report['word_count']))}")
        print(f"  Sentences:  {self.c('value', str(report['sentence_count']))}")

        # --- Topic ---
        self.section("Topic Classification")
        for topic, score in list(report["topic_scores"].items())[:4]:
            bar = "█" * int(score * 40)
            marker = " ◄ PRIMARY" if topic == report["topic"] else ""
            print(f"  {topic:<14} {self.c('pos', bar):<30} {score:.2%}{marker}")

        # --- Sentiment ---
        self.section("Sentiment Analysis")
        sent = report["sentiment"]
        color = "pos" if sent["overall"] == "POSITIVE" else (
                "neg" if sent["overall"] == "NEGATIVE" else "neu")
        print(f"  Overall:    {self.c(color, sent['overall'])}")
        print(f"  Score:      {sent['score']:+.4f}  "
              f"(+{sent['pos_words']} pos / -{sent['neg_words']} neg)")
        print(f"\n  Sentence-level breakdown:")
        for s in sent["sentences"][:4]:
            c = "pos" if s["sentiment"]=="POSITIVE" else (
                "neg" if s["sentiment"]=="NEGATIVE" else "neu")
            print(f"    [{self.c(c, s['sentiment'][:3])}] {s['sentence'][:80]}...")

        # --- Entities ---
        self.section("Named Entities")
        entities = report["entities"]
        for label, values in entities.items():
            label_display = self.ENTITY_LABELS.get(label, f"🔹 {label}")
            print(f"  {label_display}:")
            print(f"    {self.c('value', ', '.join(values[:5]))}")

        # --- Top Entities ---
        self.section("Most Mentioned Entities")
        for name, label, count in report["top_entities"]:
            label_display = self.ENTITY_LABELS.get(label, label)
            print(f"  {'●'} {name:<28} {label_display:<20} ×{count}")

        # --- Keywords ---
        self.section("Top Keywords (by frequency)")
        kw_line = "  " + "  |  ".join(
            f"{self.c('title', kw)} ({n})" for kw, n in report["keywords"][:8]
        )
        print(kw_line)

        # --- Noun Phrases ---
        self.section("Key Noun Phrases")
        for i, phrase in enumerate(report["noun_phrases"][:8], 1):
            print(f"  {i:2}. {phrase}")

        # --- Verb Actions ---
        self.section("Action Analysis (Who Does What)")
        for action in report["verb_actions"][:5]:
            subj = ", ".join(action["subject"]) or "—"
            obj  = ", ".join(action["object"])  or "—"
            print(f"  [{self.c('pos', action['verb'])}]  "
                  f"subject: {subj:<18} object: {obj}")

        # --- POS Summary ---
        self.section("POS Tag Distribution")
        pos_order = ["NOUN", "VERB", "ADJ", "ADV", "PROPN", "NUM"]
        for pos in pos_order:
            count = report["pos_summary"].get(pos, 0)
            bar = "▪" * min(count // 3, 30)
            print(f"  {pos:<8} {self.c('neu', bar)} {count}")

        self.divider("═")
        print()

    def print_similarity_results(self, query: str, results: List[Dict]):
        self.divider("═")
        print(self.c("title", f"  🔍  Similarity Search: \"{query}\""))
        self.divider("═")
        for i, r in enumerate(results, 1):
            sim = r["similarity"]
            bar = "█" * int(sim * 30)
            color = "pos" if sim > 0.85 else ("neu" if sim > 0.6 else "neg")
            print(f"\n  {i}. {self.c('title', r['title'])}")
            print(f"     {self.c(color, bar)} {sim:.4f}")
        print()

    def print_comparison(self, report1: Dict, report2: Dict, similarity: float):
        self.divider("═")
        print(self.c("title", "  📊  Article Comparison"))
        self.divider("═")
        print(f"\n  Article A: {report1['title'][:55]}")
        print(f"  Article B: {report2['title'][:55]}")
        print(f"\n  Semantic Similarity: {self.c('pos', f'{similarity:.4f}')}")
        print(f"\n  {'Attribute':<20} {'Article A':<25} {'Article B':<25}")
        self.divider("-", 70)
        attrs = [
            ("Topic",     report1["topic"],                   report2["topic"]),
            ("Sentiment", report1["sentiment"]["overall"],    report2["sentiment"]["overall"]),
            ("Words",     str(report1["word_count"]),         str(report2["word_count"])),
            ("Sentences", str(report1["sentence_count"]),     str(report2["sentence_count"])),
        ]
        for label, a, b in attrs:
            print(f"  {label:<20} {a:<25} {b:<25}")
        self.divider("═")
        print()

    def save_report(self, report: Dict, path: str):
        with open(path, "w") as f:
            json.dump(report, f, indent=2)
        print(f"  ✅  Report saved to: {path}\n")
