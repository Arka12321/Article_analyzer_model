"""
CustomNERTrainer - Fine-tune spaCy's NER on custom news entities.
Adds domain-specific entity types: TECH_COMPANY, POLITICIAN, CLIMATE_TERM
"""

import spacy
from spacy.training import Example
from spacy.util import minibatch, compounding
import random
from typing import List, Tuple


# ── Custom training data (text, {entities: [(start, end, label)]})
TRAIN_DATA: List[Tuple[str, dict]] = [
    (
        "OpenAI released a new model that surpassed Google DeepMind benchmarks.",
        {"entities": [(0, 6, "TECH_COMPANY"), (41, 56, "TECH_COMPANY")]}
    ),
    (
        "Anthropic and Mistral AI are competing in the enterprise AI market.",
        {"entities": [(0, 9, "TECH_COMPANY"), (14, 23, "TECH_COMPANY")]}
    ),
    (
        "Senator Elizabeth Warren criticized Meta and Apple over data privacy.",
        {"entities": [(8, 24, "POLITICIAN"), (37, 41, "TECH_COMPANY"), (46, 51, "TECH_COMPANY")]}
    ),
    (
        "President Joe Biden signed the climate bill alongside Senator Bernie Sanders.",
        {"entities": [(10, 19, "POLITICIAN"), (60, 75, "POLITICIAN")]}
    ),
    (
        "Carbon sequestration and net-zero emissions are central to the new climate framework.",
        {"entities": [(0, 21, "CLIMATE_TERM"), (27, 46, "CLIMATE_TERM")]}
    ),
    (
        "Deforestation and biodiversity loss threaten the Amazon ecosystem.",
        {"entities": [(0, 13, "CLIMATE_TERM"), (18, 36, "CLIMATE_TERM")]}
    ),
    (
        "Microsoft and NVIDIA announced a joint AI research initiative.",
        {"entities": [(0, 9, "TECH_COMPANY"), (14, 19, "TECH_COMPANY")]}
    ),
    (
        "Prime Minister Rishi Sunak met with Chancellor Olaf Scholz on trade policy.",
        {"entities": [(15, 26, "POLITICIAN"), (47, 58, "POLITICIAN")]}
    ),
    (
        "Renewable energy and solar power investments grew significantly last year.",
        {"entities": [(0, 16, "CLIMATE_TERM"), (21, 32, "CLIMATE_TERM")]}
    ),
    (
        "Tesla and Rivian are leading the electric vehicle revolution.",
        {"entities": [(0, 5, "TECH_COMPANY"), (10, 16, "TECH_COMPANY")]}
    ),
]


class CustomNERTrainer:
    """
    Fine-tunes spaCy NER with custom entity types for the news domain.
    Demonstrates how to extend spaCy with new entity categories.
    """

    NEW_LABELS = ["TECH_COMPANY", "POLITICIAN", "CLIMATE_TERM"]

    def __init__(self, base_model: str = "en_core_web_sm"):
        print(f"[CustomNERTrainer] Loading base model: {base_model}")
        self.nlp = spacy.load(base_model)
        self._setup_ner()

    def _setup_ner(self):
        """Add new entity labels to the existing NER component."""
        if "ner" not in self.nlp.pipe_names:
            ner = self.nlp.add_pipe("ner")
        else:
            ner = self.nlp.get_pipe("ner")

        for label in self.NEW_LABELS:
            ner.add_label(label)
            print(f"  Added label: {label}")

    def train(self, n_iter: int = 20, dropout: float = 0.35):
        """
        Run the training loop.
        Uses spaCy's recommended minibatch + compounding batch size strategy.
        """
        print(f"\n[CustomNERTrainer] Training for {n_iter} iterations...")

        # Disable all pipes except NER during training
        other_pipes = [p for p in self.nlp.pipe_names if p != "ner"]

        with self.nlp.disable_pipes(*other_pipes):
            optimizer = self.nlp.resume_training()

            for i in range(n_iter):
                random.shuffle(TRAIN_DATA)
                losses = {}

                batches = minibatch(TRAIN_DATA, size=compounding(4.0, 32.0, 1.001))
                for batch in batches:
                    examples = []
                    for text, annotations in batch:
                        doc = self.nlp.make_doc(text)
                        example = Example.from_dict(doc, annotations)
                        examples.append(example)

                    self.nlp.update(
                        examples,
                        drop=dropout,
                        losses=losses,
                        sgd=optimizer,
                    )

                if (i + 1) % 5 == 0:
                    print(f"  Iteration {i+1:3d}/{n_iter}  |  NER Loss: {losses.get('ner', 0):.4f}")

        print("[CustomNERTrainer] Training complete.\n")

    def evaluate(self, test_texts: List[str] = None):
        """Run the trained model on test sentences and print results."""
        if test_texts is None:
            test_texts = [
                "Elon Musk's xAI company is competing with OpenAI and Anthropic.",
                "Senator Kamala Harris proposed new carbon tax legislation.",
                "Methane emissions and ocean acidification are worsening.",
                "Apple and Samsung dominate the global smartphone market.",
            ]

        print("[CustomNERTrainer] Evaluation results:")
        print("-" * 60)
        for text in test_texts:
            doc = self.nlp(text)
            print(f"\n  TEXT: {text}")
            if doc.ents:
                for ent in doc.ents:
                    print(f"    → [{ent.label_}]  '{ent.text}'")
            else:
                print("    → No entities detected")
        print("-" * 60)

    def save(self, path: str = "outputs/custom_ner_model"):
        """Save the fine-tuned model to disk."""
        import os
        os.makedirs(path, exist_ok=True)
        self.nlp.to_disk(path)
        print(f"[CustomNERTrainer] Model saved to: {path}\n")

    @staticmethod
    def load(path: str):
        """Load a previously saved custom model."""
        return spacy.load(path)


def run_training_demo():
    """Demo: train custom NER and evaluate."""
    trainer = CustomNERTrainer("en_core_web_sm")
    trainer.train(n_iter=20)
    trainer.evaluate()
    trainer.save()


if __name__ == "__main__":
    run_training_demo()
