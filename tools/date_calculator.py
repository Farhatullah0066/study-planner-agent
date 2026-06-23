from datetime import datetime, date
from google.adk.tools import FunctionTool


def calculate_days_until_exam(exam_date_str: str) -> dict:
    """
    Calculates the number of days remaining until an exam date.
    
    Args:
        exam_date_str: Exam date in format 'YYYY-MM-DD' (e.g. '2026-07-05')
    
    Returns:
        Dictionary with days_remaining, exam_date, and urgency level
    """
    try:
        exam_date = datetime.strptime(exam_date_str, "%Y-%m-%d").date()
        today = date.today()
        days_remaining = (exam_date - today).days

        if days_remaining < 0:
            urgency = "PAST"
            message = f"This exam date has already passed ({abs(days_remaining)} days ago)."
        elif days_remaining == 0:
            urgency = "TODAY"
            message = "This exam is TODAY! Good luck!"
        elif days_remaining <= 3:
            urgency = "CRITICAL"
            message = f"Only {days_remaining} day(s) left! Intensive review needed."
        elif days_remaining <= 7:
            urgency = "HIGH"
            message = f"{days_remaining} days remaining. Focus heavily on this subject."
        elif days_remaining <= 14:
            urgency = "MEDIUM"
            message = f"{days_remaining} days remaining. Steady consistent study needed."
        else:
            urgency = "LOW"
            message = f"{days_remaining} days remaining. Good time to build strong foundations."

        return {
            "exam_date": exam_date_str,
            "today": str(today),
            "days_remaining": days_remaining,
            "urgency": urgency,
            "message": message
        }

    except ValueError:
        return {
            "error": f"Invalid date format: '{exam_date_str}'. Please use YYYY-MM-DD format.",
            "example": "2026-07-05"
        }


def get_study_priority_order(subjects_and_dates: list) -> dict:
    """
    Takes a list of subjects with exam dates and returns them
    sorted by priority (soonest exam = highest priority).
    
    Args:
        subjects_and_dates: List of dicts with 'subject' and 'exam_date' keys
        Example: [{"subject": "Math", "exam_date": "2026-07-05"}]
    
    Returns:
        Prioritized list with days remaining and urgency for each subject
    """
    results = []

    for item in subjects_and_dates:
        subject = item.get("subject", "Unknown")
        exam_date = item.get("exam_date", "")
        calc = calculate_days_until_exam(exam_date)
        calc["subject"] = subject
        results.append(calc)

    # Sort by days remaining (soonest first), errors go last
    results.sort(key=lambda x: x.get("days_remaining", 9999))

    return {
        "priority_order": results,
        "total_subjects": len(results)
    }


# Wrap as ADK FunctionTools for agent use
exam_days_calculator_tool = FunctionTool(func=calculate_days_until_exam)
study_priority_tool = FunctionTool(func=get_study_priority_order)