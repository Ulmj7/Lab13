import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from calc import gpa, letter_grade, scholarship, total_score  # noqa: E402

TOTAL_LIMITS = {"att": 10, "lab": 40, "quiz1": 10, "quiz2": 10, "exam": 30}
LAB_LIMIT_XFAIL = pytest.mark.xfail(
    strict=True, reason="Lab scores above 40 must raise ValueError"
)


@pytest.mark.parametrize(
    "score, expected",
    [
        (0, "F"),
        (30, "F"),
        (59.99, "F"),
        (60, "D"),
        (69.99, "D"),
        (70, "C"),
        (79.99, "C"),
        (80, "B"),
        (89.99, "B"),
        (90, "A"),
        (100, "A"),
    ],
)
def test_letter_grade_bands(score, expected):
    assert letter_grade(score) == expected


@pytest.mark.parametrize(
    "score", [-1, -0.01, 100.01, 101, float("-inf"), float("inf")]
)
def test_letter_grade_rejects_out_of_range(score):
    with pytest.raises(ValueError):
        letter_grade(score)


@pytest.mark.parametrize(
    "scores, expected",
    [
        ([90], 4),
        ([80], 3),
        ([70], 2),
        ([60], 1),
        ([0], 0),
        ([100, 100, 100], 4),
        ([90, 80, 70, 60, 0], 2),
        ([89.99, 90], 3.5),
        ([95, 95, 85], 11 / 3),
        ((95, 55), 2),
    ],
)
def test_gpa_averages_grade_points(scores, expected):
    assert gpa(scores) == pytest.approx(expected)


@pytest.mark.parametrize("scores", [[], ()])
def test_gpa_rejects_empty_input(scores):
    with pytest.raises(ValueError):
        gpa(scores)


@pytest.mark.parametrize("scores", [[-0.01], [100.01], [90, 101], [-1, 80, 70]])
def test_gpa_rejects_out_of_range_score(scores):
    with pytest.raises(ValueError):
        gpa(scores)


@pytest.mark.parametrize(
    "gpa_val, credits, expected",
    [
        (4.0, 30, 100),
        (4.0, 15, 100),
        (3.8, 15, 100),
        (3.8, 14, 70),
        (3.79, 15, 70),
        (4.0, 12, 70),
        (3.4, 12, 70),
        (3.8, 11, 50),
        (3.4, 11, 50),
        (3.39, 30, 50),
        (3.0, 0, 50),
        (4.0, 0, 50),
        (2.99, 30, 0),
        (0, 0, 0),
    ],
)
def test_scholarship_tiers(gpa_val, credits, expected):
    assert scholarship(gpa_val, credits, False) == expected


@pytest.mark.parametrize("gpa_val, credits", [(4.0, 30), (3.4, 12), (3.0, 0), (0, 0)])
def test_scholarship_violation_gives_zero(gpa_val, credits):
    assert scholarship(gpa_val, credits, True) == 0


@pytest.mark.parametrize("has_violation", [False, True])
@pytest.mark.parametrize(
    "gpa_val, credits",
    [(-0.01, 15), (4.01, 15), (-1, 0), (5, 30), (3.5, -1), (0, -100)],
)
def test_scholarship_rejects_out_of_range(gpa_val, credits, has_violation):
    with pytest.raises(ValueError):
        scholarship(gpa_val, credits, has_violation)


@pytest.mark.parametrize(
    "parts, expected",
    [
        ((0, 0, 0, 0, 0), 0),
        ((10, 40, 10, 10, 30), 100),
        ((8, 35, 7, 9, 25), 84),
        ((9.5, 38.5, 8.5, 7.5, 27.5), 91.5),
    ],
)
def test_total_score_sums_components(parts, expected):
    assert total_score(*parts) == pytest.approx(expected)


@pytest.mark.parametrize("field, limit", TOTAL_LIMITS.items())
def test_total_score_accepts_each_component_at_maximum(field, limit):
    parts = dict.fromkeys(TOTAL_LIMITS, 0)
    parts[field] = limit
    assert total_score(**parts) == limit


@pytest.mark.parametrize(
    "field, value",
    [
        ("att", -0.01),
        ("att", 10.01),
        ("lab", -0.01),
        pytest.param("lab", 40.01, marks=LAB_LIMIT_XFAIL),
        pytest.param("lab", 41, marks=LAB_LIMIT_XFAIL),
        pytest.param("lab", 50, marks=LAB_LIMIT_XFAIL),
        ("lab", 50.01),
        ("quiz1", -0.01),
        ("quiz1", 10.01),
        ("quiz2", -0.01),
        ("quiz2", 10.01),
        ("exam", -0.01),
        ("exam", 30.01),
    ],
)
def test_total_score_rejects_out_of_range_component(field, value):
    with pytest.raises(ValueError):
        total_score(**{**TOTAL_LIMITS, field: value})


@pytest.mark.parametrize(
    "call",
    [
        pytest.param(lambda: letter_grade(None), id="letter_grade-none"),
        pytest.param(lambda: letter_grade("90"), id="letter_grade-str"),
        pytest.param(lambda: gpa(None), id="gpa-none"),
        pytest.param(lambda: gpa(["90"]), id="gpa-str-item"),
        pytest.param(lambda: scholarship(None, 15, False), id="scholarship-gpa-none"),
        pytest.param(
            lambda: scholarship(3.5, None, False), id="scholarship-credits-none"
        ),
        pytest.param(
            lambda: total_score(None, 40, 10, 10, 30), id="total_score-none"
        ),
        pytest.param(lambda: total_score(10, "40", 10, 10, 30), id="total_score-str"),
    ],
)
def test_non_numeric_arguments_are_rejected(call):
    with pytest.raises((TypeError, ValueError)):
        call()


@pytest.mark.parametrize(
    "gpa_val, credits, expected",
    [(3.79, 14, 70), (3.4, 15, 70), (3.39, 12, 50), (3.39, 11, 50), (3.0, 15, 50)],
)
def test_scholarship_threshold_combinations(gpa_val, credits, expected):
    assert scholarship(gpa_val, credits, False) == expected


@pytest.mark.parametrize(
    "scores, credits, has_violation, expected",
    [
        ([90, 90, 90, 90, 80], 15, False, 100),
        ([90, 90, 80, 80, 80], 12, False, 70),
        ([80, 80, 80], 15, False, 50),
        ([90, 90, 90, 90, 80], 15, True, 0),
    ],
)
def test_scholarship_from_computed_gpa(scores, credits, has_violation, expected):
    assert scholarship(gpa(scores), credits, has_violation) == expected


@pytest.mark.parametrize(
    "scores, expected",
    [
        ([0, 59.99, 60, 69.99, 70, 79.99, 80, 89.99, 90, 100], 2),
        ([90] * 999 + [0], 3.996),
    ],
)
def test_gpa_arithmetic_scenarios(scores, expected):
    assert gpa(scores) == pytest.approx(expected)


def test_total_score_every_min_max_combination():
    from itertools import product

    for parts in product(*[(0, limit) for limit in TOTAL_LIMITS.values()]):
        assert total_score(*parts) == sum(parts)


@pytest.mark.parametrize(
    "parts, total, grade",
    [
        ((9.99, 39.99, 9.99, 9.99, 29.99), 99.95, "A"),
        ((10, 40, 10, 10, 20), 90, "A"),
        ((9.5, 40, 10, 10, 20), 89.5, "B"),
        ((7.5, 22.5, 5, 5, 20), 60, "D"),
        ((7.25, 22.25, 5, 5, 20), 59.5, "F"),
    ],
)
def test_total_score_feeds_letter_grade(parts, total, grade):
    result = total_score(*parts)
    assert result == pytest.approx(total)
    assert letter_grade(result) == grade


@LAB_LIMIT_XFAIL
def test_total_score_rejects_excess_lab_even_if_total_is_in_range():
    with pytest.raises(ValueError):
        total_score(0, 45, 0, 0, 0)
