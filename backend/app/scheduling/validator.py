from app.config.timetable import WORKING_DAYS, PERIOD_TIMES


def validate_total_periods(subjects):
    """
    Checks whether the total required periods fit
    into the available timetable slots.
    """

    total_required_periods = sum(
        subject.periods_per_week for subject in subjects
    )

    total_available_periods = len(WORKING_DAYS) * len(PERIOD_TIMES["Monday"])

    return {
        "required_periods": total_required_periods,
        "available_periods": total_available_periods,
        "is_valid": total_required_periods <= total_available_periods
    }