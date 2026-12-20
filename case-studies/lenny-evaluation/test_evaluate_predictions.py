from dataclasses import replace
from fractions import Fraction
from unittest import TestCase

from evaluate_predictions import Prediction, example, score


class EvaluationTests(TestCase):
    def test_scores_use_the_same_complete_windows(self):
        result = score(example())
        self.assertEqual(result.windows, 3)
        self.assertEqual(result.challenger_brier, Fraction(14, 75))
        self.assertEqual(result.market_brier, Fraction(3, 25))
        self.assertEqual(result.improvement, Fraction(-1, 15))

    def test_future_market_quote_is_rejected(self):
        window = example()[0]
        late = Prediction(Fraction(9, 10), window.decision_at + 1)
        with self.assertRaisesRegex(ValueError, "decision time"):
            score([replace(window, market=late)])

    def test_unsettled_or_early_outcome_is_rejected(self):
        window = example()[0]
        with self.assertRaisesRegex(ValueError, "settlement"):
            score([replace(window, settled_at=window.decision_at)])
        with self.assertRaisesRegex(ValueError, "settlement"):
            score([replace(window, outcome_up=None)])

    def test_duplicates_and_empty_samples_are_rejected(self):
        with self.assertRaisesRegex(ValueError, "duplicate"):
            score([example()[0]] * 2)
        with self.assertRaisesRegex(ValueError, "complete paired"):
            score(iter(()))

    def test_probability_is_bounded(self):
        window = example()[0]
        invalid = Prediction(Fraction(11, 10), window.decision_at)
        with self.assertRaisesRegex(ValueError, "probability"):
            score([replace(window, challenger=invalid)])
