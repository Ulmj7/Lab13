import pytest
from hypothesis import example, given, strategies as st

import calc


GRADE_POINTS = {"A": 4, "B": 3, "C": 2, "D": 1, "F": 0}
VALID_GRADES = st.floats(min_value=0, max_value=100, allow_nan=False)
GRADE_LISTS = st.lists(VALID_GRADES, min_size=1, max_size=20)
VALID_GPAS = st.floats(min_value=0, max_value=4, allow_nan=False)
CREDITS = st.integers(min_value=0, max_value=60)

SCORE_LIMITS = (("att", 10), ("lab", 40), ("quiz1", 10), ("quiz2", 10), ("exam", 30))
VALID_COMPONENTS = st.tuples(
    *(st.integers(min_value=0, max_value=upper) for _, upper in SCORE_LIMITS)
)
INVALID_COMPONENTS = [
    pytest.param(
        field_index,
        side,
        id=f"{field}-{side}",
        marks=(
            pytest.mark.xfail(strict=True, reason="The lab check accepts values above 40")
            if (field, side) == ("lab", "above")
            else ()
        ),
    )
    for field_index, (field, _) in enumerate(SCORE_LIMITS)
    for side in ("below", "above")
]


@given(score=VALID_GRADES)
def test_letter_grade_in_valid_set(score):
    assert calc.letter_grade(score) in GRADE_POINTS


@given(first=VALID_GRADES, second=VALID_GRADES)
def test_letter_grade_points_are_monotone(first, second):
    lower, upper = sorted((first, second))
    assert GRADE_POINTS[calc.letter_grade(lower)] <= GRADE_POINTS[calc.letter_grade(upper)]


@pytest.mark.parametrize("boundary", [0, 100], ids=["below", "above"])
@given(distance=st.integers(min_value=1, max_value=10_000))
def test_letter_grade_rejects_out_of_range_scores(boundary, distance):
    score = -distance if boundary == 0 else 100 + distance
    with pytest.raises(ValueError):
        calc.letter_grade(score)


@given(scores=GRADE_LISTS)
def test_gpa_in_valid_range(scores):
    assert 0 <= calc.gpa(scores) <= 4


@given(scores=GRADE_LISTS, copies=st.integers(min_value=2, max_value=5))
def test_gpa_is_invariant_under_repeating_the_list(scores, copies):
    assert calc.gpa(scores * copies) == pytest.approx(calc.gpa(scores))


def test_gpa_rejects_empty_list():
    with pytest.raises(ValueError):
        calc.gpa([])


@given(gpa=VALID_GPAS, credits=CREDITS, violation=st.booleans())
def test_scholarship_in_valid_set(gpa, credits, violation):
    assert calc.scholarship(gpa, credits, violation) in {0, 50, 70, 100}


@given(gpa=VALID_GPAS, credits=CREDITS)
def test_violation_overrides_scholarship(gpa, credits):
    assert calc.scholarship(gpa, credits, True) == 0


@given(gpa=VALID_GPAS, first=CREDITS, second=CREDITS)
def test_scholarship_is_monotone_in_credits(gpa, first, second):
    lower, upper = sorted((first, second))
    assert calc.scholarship(gpa, lower, False) <= calc.scholarship(gpa, upper, False)


@pytest.mark.parametrize(
    ("gpa_val", "credits"),
    [(-1, 15), (5, 15), (4, -1)],
    ids=["gpa-below", "gpa-above", "credits-below"],
)
@given(violation=st.booleans())
def test_scholarship_rejects_invalid_arguments(gpa_val, credits, violation):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, violation)


@given(valid_scores=VALID_COMPONENTS)
def test_total_score_in_valid_range(valid_scores):
    assert 0 <= calc.total_score(*valid_scores) <= 100


@given(valid_scores=VALID_COMPONENTS)
def test_total_score_is_invariant_under_swapping_quizzes(valid_scores):
    att, lab, quiz1, quiz2, exam = valid_scores
    assert calc.total_score(att, lab, quiz1, quiz2, exam) == calc.total_score(
        att, lab, quiz2, quiz1, exam
    )


@pytest.mark.parametrize(("field_index", "side"), INVALID_COMPONENTS)
@given(valid_scores=VALID_COMPONENTS, distance=st.integers(min_value=1, max_value=10_000))
@example(valid_scores=(0, 0, 0, 0, 0), distance=1)
def test_total_score_rejects_one_invalid_component(field_index, side, valid_scores, distance):
    scores = list(valid_scores)
    upper = SCORE_LIMITS[field_index][1]
    scores[field_index] = -distance if side == "below" else upper + distance
    with pytest.raises(ValueError):
        calc.total_score(*scores)
