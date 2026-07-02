from app.config.timetable import WORKING_DAYS, PERIOD_TIMES
import random


def create_empty_timetable():
    timetable = {}

    for day in WORKING_DAYS:
        timetable[day] = []

        for period in range(len(PERIOD_TIMES[day])):
            timetable[day].append({
                "period": period + 1,
                "time": PERIOD_TIMES[day][period],
                "subject": None
            })

    return timetable


def initialize_remaining_periods(subjects):
    remaining = {}

    for subject in subjects:
        remaining[subject.name] = subject.periods_per_week

    return remaining


def can_place_block(day_slots, start_index, block_size):
    if start_index + block_size > len(day_slots):
        return False

    for i in range(start_index, start_index + block_size):
        if day_slots[i]["subject"] is not None:
            return False

    return True


def place_block(day_slots, start_index, subject_name, block_size, remaining_periods):
    for i in range(start_index, start_index + block_size):
        day_slots[i]["subject"] = subject_name
        remaining_periods[subject_name] -= 1


def place_lab_subjects(timetable, subjects, remaining_periods):
    lab_subjects = [
        subject for subject in subjects
        if subject.session_type.lower() == "lab"
    ]

    for subject in lab_subjects:
        block_size = subject.min_consecutive_periods
        placed = False

        days = WORKING_DAYS.copy()
        random.shuffle(days)

        for day in days:
            day_slots = timetable[day]

            possible_starts = list(range(len(day_slots)))
            random.shuffle(possible_starts)

            for start_index in possible_starts:
                if can_place_block(day_slots, start_index, block_size):
                    place_block(
                        day_slots,
                        start_index,
                        subject.name,
                        block_size,
                        remaining_periods
                    )
                    placed = True
                    break

            if placed:
                break


def get_candidate_subjects(subjects, remaining_periods):
    candidates = []

    for subject in subjects:
        if subject.session_type.lower() == "lab":
            continue

        if remaining_periods[subject.name] > 0:
            candidates.append(subject)

    return candidates


def place_theory_subject(slot, subject, remaining_periods):
    slot["subject"] = subject.name
    remaining_periods[subject.name] -= 1


def count_subject_in_day(day_slots, subject_name):
    count = 0

    for slot in day_slots:
        if slot["subject"] == subject_name:
            count += 1

    return count


def count_subject_in_period(timetable, period_index, subject_name):
    count = 0

    for day in WORKING_DAYS:
        if period_index < len(timetable[day]):
            if timetable[day][period_index]["subject"] == subject_name:
                count += 1

    return count


def select_best_subject(candidates, timetable, day, period_index, remaining_periods):
    scored_candidates = []

    for subject in candidates:
        subject_name = subject.name

        day_count = count_subject_in_day(timetable[day], subject_name)
        period_count = count_subject_in_period(timetable, period_index, subject_name)

        score = remaining_periods[subject_name] * 10

        if day_count == 0:
            score += 5
        elif day_count == 1:
            score += 1
        else:
            score -= 10

        score -= period_count * 3

        score += random.random()

        scored_candidates.append((score, subject))

    scored_candidates.sort(key=lambda item: item[0], reverse=True)

    return scored_candidates[0][1]


def generate_timetable(subjects):
    timetable = create_empty_timetable()
    remaining_periods = initialize_remaining_periods(subjects)

    place_lab_subjects(timetable, subjects, remaining_periods)

    day_order = WORKING_DAYS.copy()
    random.shuffle(day_order)

    for day in day_order:
        for period_index, slot in enumerate(timetable[day]):
            if slot["subject"] is not None:
                continue

            candidates = get_candidate_subjects(subjects, remaining_periods)

            if not candidates:
                slot["subject"] = "Free"
                continue

            best_subject = select_best_subject(
                candidates,
                timetable,
                day,
                period_index,
                remaining_periods
            )

            place_theory_subject(slot, best_subject, remaining_periods)

    return {
        "timetable": timetable,
        "remaining_periods": remaining_periods
    }