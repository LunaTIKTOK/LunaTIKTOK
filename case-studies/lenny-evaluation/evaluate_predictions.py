"""Score paired, pre-decision forecasts on invented settled windows."""

from collections.abc import Iterable
from dataclasses import dataclass
from fractions import Fraction


@dataclass(frozen=True)
class Prediction:
    probability_up: Fraction
    observed_at: int


@dataclass(frozen=True)
class Window:
    window_id: str
    decision_at: int
    settled_at: int
    outcome_up: bool
    challenger: Prediction
    market: Prediction


@dataclass(frozen=True)
class Score:
    windows: int
    challenger_brier: Fraction
    market_brier: Fraction

    @property
    def improvement(self) -> Fraction:
        """Positive means the challenger had lower squared prediction error."""
        return self.market_brier - self.challenger_brier


def squared_error(
    prediction: Prediction, decision_at: int, outcome_up: bool
) -> Fraction:
    if type(prediction.observed_at) is not int or type(decision_at) is not int:
        raise ValueError("forecast and decision timestamps must be integers")
    if prediction.observed_at > decision_at:
        raise ValueError("forecast was not available at decision time")
    if not isinstance(prediction.probability_up, Fraction):
        raise ValueError("probability must be an exact Fraction")
    if not 0 <= prediction.probability_up <= 1:
        raise ValueError("probability must be between zero and one")
    return (prediction.probability_up - int(outcome_up)) ** 2


def score(windows: Iterable[Window]) -> Score:
    """Weight each unique, completely observed window once on both sides."""
    seen: set[str] = set()
    challenger_sum = market_sum = Fraction(0)
    for window in windows:
        if not window.window_id or window.window_id in seen:
            raise ValueError("missing or duplicate window id")
        if (
            type(window.outcome_up) is not bool
            or type(window.decision_at) is not int
            or type(window.settled_at) is not int
            or window.settled_at <= window.decision_at
        ):
            raise ValueError("window has no valid later settlement")
        challenger_sum += squared_error(
            window.challenger, window.decision_at, window.outcome_up
        )
        market_sum += squared_error(
            window.market, window.decision_at, window.outcome_up
        )
        seen.add(window.window_id)
    if not seen:
        raise ValueError("no complete paired windows")
    return Score(len(seen), challenger_sum / len(seen), market_sum / len(seen))


def example() -> list[Window]:
    return [
        Window(
            "A",
            10,
            20,
            True,
            Prediction(Fraction(4, 5), 9),
            Prediction(Fraction(3, 5), 10),
        ),
        Window(
            "B",
            30,
            40,
            False,
            Prediction(Fraction(3, 5), 29),
            Prediction(Fraction(2, 5), 30),
        ),
        Window(
            "C",
            50,
            60,
            True,
            Prediction(Fraction(3, 5), 50),
            Prediction(Fraction(4, 5), 50),
        ),
    ]


if __name__ == "__main__":
    result = score(example())
    print(f"Synthetic windows: {result.windows}")
    print(f"Challenger Brier: {float(result.challenger_brier):.4f}")
    print(f"Market Brier:     {float(result.market_brier):.4f}")
    print(f"Improvement:     {float(result.improvement):+.4f}")
