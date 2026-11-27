"""Basic tests for the two custom, side-effect-free tools."""
from tools import build_study_schedule, calculate_practice_time


def test_practice_time_calculation():
    result = calculate_practice_time.invoke(
        {"problem_count": 12, "minutes_per_problem": 25, "revision_minutes": 30}
    )
    assert "330 minutes" in result


def test_practice_time_rejects_negative_count():
    result = calculate_practice_time.invoke(
        {"problem_count": -1, "minutes_per_problem": 20, "revision_minutes": 0}
    )
    assert "between 0 and 500" in result


def test_schedule_contains_topics():
    result = build_study_schedule.invoke(
        {"topics": "Arrays, Trees", "days": 4, "hours_per_day": 2}
    )
    assert "Arrays" in result
    assert "Trees" in result


def test_schedule_rejects_empty_topics():
    result = build_study_schedule.invoke(
        {"topics": " , ", "days": 3, "hours_per_day": 1}
    )
    assert "at least one topic" in result
