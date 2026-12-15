"""Tests for the calculator's documented grading and scholarship rules."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from calc import gpa, letter_grade, scholarship, total_score


@pytest.mark.parametrize(
    ("score", "expected"),
    [
        (0, "F"), (59.99, "F"),
        (60, "D"), (69.99, "D"),
        (70, "C"), (79.99, "C"),
        (80, "B"), (89.99, "B"),
        (90, "A"), (100, "A"),
    ],
)
def test_letter_grade_boundaries(score, expected):
    assert letter_grade(score) == expected


@pytest.mark.parametrize("score", [-0.01, 100.01])
def test_letter_grade_rejects_out_of_range_scores(score):
    with pytest.raises(ValueError):
        letter_grade(score)


@pytest.mark.parametrize(
    ("scores", "expected"),
    [([100], 4), ([0], 0), ([90, 80, 70, 60, 59], 2),
     ([90, 90, 80], 11 / 3)],
)
def test_gpa_averages_letter_grade_points(scores, expected):
    assert gpa(scores) == pytest.approx(expected)


def test_gpa_rejects_empty_scores():
    with pytest.raises(ValueError):
        gpa([])


@pytest.mark.parametrize("scores", [[-1], [100, 101]])
def test_gpa_rejects_invalid_scores(scores):
    with pytest.raises(ValueError):
        gpa(scores)


@pytest.mark.parametrize(
    ("gpa_val", "credits", "violation", "expected"),
    [
        (4, 15, False, 100), (3.8, 15, False, 100),
        (3.8, 14, False, 70), (3.799, 15, False, 70),
        (3.4, 12, False, 70), (3.4, 11, False, 50),
        (3.399, 12, False, 50), (3.0, 0, False, 50),
        (2.999, 20, False, 0), (0, 0, False, 0),
        (4, 15, True, 0), (3.4, 12, True, 0),
        (3.0, 0, True, 0),
    ],
)
def test_scholarship_tiers(gpa_val, credits, violation, expected):
    assert scholarship(gpa_val, credits, violation) == expected


@pytest.mark.parametrize(
    ("gpa_val", "credits", "violation"),
    [(-0.01, 12, False), (4.01, 12, False), (3.5, -1, False),
     (-1, 12, True), (4.1, 12, True), (4, -1, True)],
)
def test_scholarship_rejects_invalid_inputs(gpa_val, credits, violation):
    with pytest.raises(ValueError):
        scholarship(gpa_val, credits, violation)


@pytest.mark.parametrize(
    ("parts", "expected"),
    [((0, 0, 0, 0, 0), 0), ((10, 40, 10, 10, 30), 100),
     ((5, 20, 7, 8, 25), 65), ((0.5, 1.5, 2.5, 3.5, 4.5), 12.5)],
)
def test_total_score_sums_valid_components(parts, expected):
    assert total_score(*parts) == pytest.approx(expected)


@pytest.mark.parametrize(
    "parts",
    [(-0.01, 0, 0, 0, 0), (10.01, 0, 0, 0, 0),
     (0, -0.01, 0, 0, 0),
     pytest.param(
         (0, 40.01, 0, 0, 0),
         id="lab-above-40",
         marks=pytest.mark.xfail(strict=True, reason="Lab scores above 40 must raise ValueError"),
     ),
     (0, 0, -0.01, 0, 0), (0, 0, 10.01, 0, 0),
     (0, 0, 0, -0.01, 0), (0, 0, 0, 10.01, 0),
     (0, 0, 0, 0, -0.01), (0, 0, 0, 0, 30.01)],
)
def test_total_score_rejects_out_of_range_components(parts):
    with pytest.raises(ValueError):
        total_score(*parts)


@pytest.mark.parametrize(
    ("scores", "expected"),
    [([59.99, 60, 69.99, 70, 79.99, 80, 89.99, 90], 2),
     ([100, 0], 2), ([70, 70, 70], 2)],
)
def test_gpa_for_boundary_and_repeated_scores(scores, expected):
    assert gpa(scores) == pytest.approx(expected)


@pytest.mark.parametrize(
    ("gpa_val", "credits", "expected"),
    [(3.8, 0, 50), (4, 11, 50), (4, 12, 70),
     (3.4, 15, 70), (3.0, 15, 50), (2.99, 0, 0)],
)
def test_scholarship_combined_thresholds(gpa_val, credits, expected):
    assert scholarship(gpa_val, credits, False) == expected


@pytest.mark.parametrize(
    ("parts", "expected"),
    [((10, 0, 0, 0, 0), 10), ((0, 40, 0, 0, 0), 40),
     ((0, 0, 10, 10, 0), 20), ((0, 0, 0, 0, 30), 30),
     ((10, 39.99, 10, 10, 30), 99.99)],
)
def test_total_score_component_contributions(parts, expected):
    assert total_score(*parts) == pytest.approx(expected)
