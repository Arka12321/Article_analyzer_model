"""
Interactive CLI — type your own text and get instant NLP analysis.
Run: python cli.py
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from analyzer import NewsAnalyzer
from reporter import ReportPrinter


def run_cli():
    print("\n" + "="*60)
    print("   🖥️   NEWS ANALYZER — Interactive CLI")
    print("="*60)
    print("  Paste any news text and get instant NLP analysis.")
    print("  Type 'quit' to exit.\n")

    analyzer = NewsAnalyzer("en_core_web_sm")
    printer  = ReportPrinter()

    while True:
        print("-"*60)
        title = input("  📰  Article Title (or 'quit'): ").strip()
        if title.lower() == "quit":
            print("\n  Goodbye! 👋\n")
            break

        print("  📝  Paste article text (press Enter twice when done):")
        lines = []
        while True:
            line = input()
            if line == "":
                if lines:
                    break
            else:
                lines.append(line)
        text = " ".join(lines)

        if not text:
            print("  ⚠️  No text provided. Try again.")
            continue

        print("\n  ⏳  Analyzing...\n")
        report = analyzer.full_report({"title": title, "text": text})
        printer.print_report(report)

        # Quick summary line
        topic   = report["topic"]
        sent    = report["sentiment"]["overall"]
        top_ent = report["top_entities"][0][0] if report["top_entities"] else "N/A"
        print(f"  ✅  Summary: [{topic}] | Sentiment: {sent} | Top entity: {top_ent}\n")


if __name__ == "__main__":
    run_cli()
