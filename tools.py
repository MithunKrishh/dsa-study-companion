"""Small, safe tools for the DSA Study Companion.

Tools only calculate or draft text. They never send messages, delete data,
make purchases, or perform actions outside this application.
"""
from langchain_core.tools import tool


@tool
def build_study_schedule(topics: str, days: int, hours_per_day: float) -> str:
    """Create a simple study schedule by distributing the available study hours across the topics supplied by the student."""
    topic_list = [item.strip() for item in topics.split(",") if item.strip()]
    if not topic_list:
        return "Please provide at least one topic, separated by commas."
    if days < 1 or days > 90:
        return "Please choose a study period between 1 and 90 days."
    if hours_per_day <= 0 or hours_per_day > 16:
        return "Hours per day must be greater than 0 and no more than 16."
    total_hours = days * hours_per_day
    per_topic = total_hours / len(topic_list)
    lines = [
        f"Study plan: {days} day(s), {hours_per_day:g} hour(s) per day.",
        f"Total available study time: {total_hours:g} hours.",
        f"Suggested allocation: about {per_topic:.1f} hours per topic.",
        "",
    ]
    for index, topic in enumerate(topic_list, start=1):
        day = ((index - 1) % days) + 1
        lines.append(f"- Day {day}: {topic} ({per_topic:.1f} hours total across the plan)")
    lines.append("Tip: reserve the final 15–20% of your time for revision and solving problems.")
    return "\n".join(lines)


@tool
def calculate_practice_time(problem_count: int, minutes_per_problem: float, revision_minutes: int = 0) -> str:
    """Calculate the total time needed to practise a given number of DSA problems, including optional revision time."""
    if problem_count < 0 or problem_count > 500:
        return "Problem count must be between 0 and 500."
    if minutes_per_problem < 0 or minutes_per_problem > 600:
        return "Minutes per problem must be between 0 and 600."
    if revision_minutes < 0 or revision_minutes > 10000:
        return "Revision minutes must be between 0 and 10000."
    practice = problem_count * minutes_per_problem
    total = practice + revision_minutes
    hours = int(total // 60)
    minutes = total % 60
    return (
        f"Practice time: {practice:g} minutes. "
        f"Revision time: {revision_minutes} minutes. "
        f"Total: {total:g} minutes ({hours} hour(s) and {minutes:g} minute(s))."
    )


TOOLS = [build_study_schedule, calculate_practice_time]
