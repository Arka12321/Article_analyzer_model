"""
NewsPipeline - Orchestrates the full analysis workflow.
Runs batch analysis, similarity search, comparison, and trending topics.
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from analyzer import NewsAnalyzer
from reporter import ReportPrinter
from data.sample_articles import ARTICLES
from collections import Counter, defaultdict
from typing import List, Dict


class NewsPipeline:
    """
    High-level pipeline that wires together NewsAnalyzer and ReportPrinter
    for batch processing, comparison, similarity search, and trend analysis.
    """

    def __init__(self, model: str = "en_core_web_sm"):
        self.analyzer = NewsAnalyzer(model)
        self.printer  = ReportPrinter()
        self.reports: List[Dict] = []

    # ------------------------------------------------------------------ #
    #  Batch Processing
    # ------------------------------------------------------------------ #

    def run_batch(self, articles: List[Dict]) -> List[Dict]:
        """Process all articles and store reports."""
        print(f"\n{'='*60}")
        print(f"  🚀  Running batch analysis on {len(articles)} articles")
        print(f"{'='*60}\n")

        for article in articles:
            report = self.analyzer.full_report(article)
            report["_meta"] = {
                "source": article.get("source", ""),
                "date":   article.get("date", ""),
                "id":     article.get("id", ""),
            }
            self.reports.append(report)

        print(f"  ✅  Batch complete. {len(self.reports)} articles analyzed.\n")
        return self.reports

    def print_all_reports(self):
        """Print individual reports for each article."""
        for report in self.reports:
            self.printer.print_report(report, report.get("_meta", {}))

    # ------------------------------------------------------------------ #
    #  Trending Topics & Entities
    # ------------------------------------------------------------------ #

    def trending_entities(self, top_n: int = 10) -> Dict:
        """
        Aggregate entity mentions across all articles to find
        the most talked-about people, organizations, and places.
        """
        person_counter = Counter()
        org_counter    = Counter()
        place_counter  = Counter()

        for report in self.reports:
            entities = report.get("entities", {})
            for p in entities.get("PERSON", []):
                person_counter[p] += 1
            for o in entities.get("ORG", []):
                org_counter[o] += 1
            for g in entities.get("GPE", []) + entities.get("LOC", []):
                place_counter[g] += 1

        return {
            "top_people":        person_counter.most_common(top_n),
            "top_organizations": org_counter.most_common(top_n),
            "top_places":        place_counter.most_common(top_n),
        }

    def topic_distribution(self) -> Dict[str, int]:
        """Count articles per primary topic across the batch."""
        dist: Counter = Counter()
        for report in self.reports:
            dist[report["topic"]] += 1
        return dict(dist.most_common())

    def sentiment_overview(self) -> Dict:
        """Summarize sentiment distribution across all articles."""
        dist: Counter = Counter()
        scores = []
        for report in self.reports:
            dist[report["sentiment"]["overall"]] += 1
            scores.append(report["sentiment"]["score"])
        avg_score = round(sum(scores) / len(scores), 4) if scores else 0
        return {"distribution": dict(dist), "average_score": avg_score}

    def print_trends(self):
        """Print a trends dashboard across all analyzed articles."""
        p = self.printer

        p.divider("═")
        print(p.c("title", "  📈  TRENDS DASHBOARD"))
        p.divider("═")

        # Topic Distribution
        p.section("Article Topics")
        for topic, count in self.topic_distribution().items():
            bar = "█" * (count * 5)
            print(f"  {topic:<14} {p.c('pos', bar)} {count} article(s)")

        # Sentiment Overview
        p.section("Overall Sentiment Across All Articles")
        overview = self.sentiment_overview()
        for label, count in overview["distribution"].items():
            color = "pos" if label=="POSITIVE" else ("neg" if label=="NEGATIVE" else "neu")
            print(f"  {p.c(color, label):<20} {count} article(s)")
        print(f"  Average Sentiment Score: {overview['average_score']:+.4f}")

        # Trending Entities
        trends = self.trending_entities()

        p.section("🔥  Most Mentioned People")
        for name, count in trends["top_people"][:6]:
            print(f"  {'👤'} {name:<30} ×{count}")

        p.section("🔥  Most Mentioned Organizations")
        for org, count in trends["top_organizations"][:6]:
            print(f"  {'🏢'} {org:<30} ×{count}")

        p.section("🔥  Most Mentioned Locations")
        for place, count in trends["top_places"][:6]:
            print(f"  {'🌍'} {place:<30} ×{count}")

        p.divider("═")
        print()

    # ------------------------------------------------------------------ #
    #  Similarity Search
    # ------------------------------------------------------------------ #

    def similarity_search(self, query: str):
        """Find articles most semantically similar to a query string."""
        article_texts = [
            {"title": r["title"], "text": r["title"]}
            for r in self.reports
        ]
        results = self.analyzer.find_most_similar(query, article_texts)
        self.printer.print_similarity_results(query, results)

    # ------------------------------------------------------------------ #
    #  Article Comparison
    # ------------------------------------------------------------------ #

    def compare_articles(self, idx1: int, idx2: int):
        """
        Compare two articles by index (0-based).
        Shows side-by-side attributes and semantic similarity score.
        """
        if idx1 >= len(self.reports) or idx2 >= len(self.reports):
            print("  ❌  Invalid article indices.")
            return

        r1 = self.reports[idx1]
        r2 = self.reports[idx2]

        # Get original texts for similarity
        text1 = ARTICLES[idx1]["text"]
        text2 = ARTICLES[idx2]["text"]
        sim = self.analyzer.article_similarity(text1, text2)

        self.printer.print_comparison(r1, r2, sim)


# ======================================================================= #
#  MAIN ENTRY POINT
# ======================================================================= #

def main():
    print("\n" + "="*60)
    print("   📰  NEWS ARTICLE ANALYZER — spaCy NLP Pipeline")
    print("="*60)

    # Initialize pipeline
    pipeline = NewsPipeline(model="en_core_web_sm")

    # ── Step 1: Batch analyze all articles
    pipeline.run_batch(ARTICLES)

    # ── Step 2: Print full report for first 2 articles (demo)
    print("\n\n" + "="*60)
    print("   📄  INDIVIDUAL ARTICLE REPORTS (showing 2 of 6)")
    print("="*60)
    for report in pipeline.reports[:2]:
        pipeline.printer.print_report(report, report.get("_meta", {}))

    # ── Step 3: Print trends dashboard
    pipeline.print_trends()

    # ── Step 4: Similarity search
    pipeline.similarity_search("artificial intelligence machine learning")
    pipeline.similarity_search("climate change environment policy")

    # ── Step 5: Compare two articles
    pipeline.compare_articles(0, 5)  # Tech vs Politics
    pipeline.compare_articles(2, 3)  # Health vs Environment

    # ── Step 6: Save all reports to JSON
    import json, os
    os.makedirs("outputs", exist_ok=True)
    with open("outputs/all_reports.json", "w") as f:
        json.dump(pipeline.reports, f, indent=2)
    print("  ✅  All reports saved to outputs/all_reports.json")
    print("\n  🎉  Analysis complete!\n")


if __name__ == "__main__":
    main()
