"""
Educational breast-tumor feature classification demonstration.

IMPORTANT:
This uses invented example values and arbitrary teaching thresholds.
It is NOT a medical device, validated model, screening tool, or diagnosis.
Do not enter real patient data or use its output for healthcare decisions.
"""


def classify_demo_features(mean_radius, mean_texture, mean_perimeter):
    """
    Return an illustrative category from three numeric example features.

    The thresholds are deliberately simplified and are not clinically valid.
    """
    values = (mean_radius, mean_texture, mean_perimeter)

    # Ensure the caller supplied numeric values.
    try:
        radius, texture, perimeter = (float(value) for value in values)
    except (TypeError, ValueError):
        raise ValueError("All feature values must be numbers.")

    # Reject impossible negative measurements in this toy example.
    if any(value < 0 for value in (radius, texture, perimeter)):
        raise ValueError("Feature values cannot be negative.")

    # These arbitrary thresholds exist only to demonstrate if/else logic.
    # They must never be interpreted as real clinical cut-offs.
    if radius >= 17 or perimeter >= 110 or texture >= 25:
        return "Higher-concern demo pattern"

    return "Lower-concern demo pattern"


def get_demo_explanation(category):
    """Explain the educational output without making a medical recommendation."""
    if category == "Higher-concern demo pattern":
        return (
            "The invented example crossed one or more teaching thresholds. "
            "This is not evidence of cancer."
        )

    return (
        "The invented example did not cross the teaching thresholds. "
        "This does not rule out cancer or indicate that a person is healthy."
    )
