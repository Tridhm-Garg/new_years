# New Year's Resolution Tracker
# Write your program in this file. It's the one you turn in.
# Work in order: Level 1 first, then 2, 3, 4, 5. Run "python check.py" any time.
#
# My plan:
#

from datetime import date, timedelta

from data import CHECKINS, GOALS, RAW_LOG, TODAY


# -------- Level 1 --------
# How many different days have a check in for this resolution.
def days_done(checkins, resolution):
    days = set()
    for checkin in checkins:
        if checkin[1] == resolution:
            days.add(checkin[0])
    return len(days)


# -------- Level 2 --------
# (longest, current) streak of days in a row. A missed day breaks it.
def daily_streaks(checkins, resolution, today):
    days = set()
    today = date.fromisoformat(today)
    for day, res in checkins:
        if res == resolution:
            days.add(date.fromisoformat(day))
    longest = 0
    streak = 0
    previous = None
    for day in sorted(days):
        if day > today:
            break
        if previous is not None and day == previous + timedelta(days=1):
            streak += 1
        else:
            streak = 1
        longest = max(longest, streak)
        previous = day
    current = 0
    day = today
    while day in days:
        current += 1
        day -= timedelta(days=1)
    return (longest, current)


# -------- Level 3 --------
# Same as Level 2, with one freeze per calendar month.
def freeze_streaks(checkins, resolution, today):
    days = set()
    today = date.fromisoformat(today)
    for checkin in checkins:
        if checkin[1] == resolution:
            day = date.fromisoformat(checkin[0])
            if day <= today:
                days.add(day)
    if not days:
        return (0, 0)
    longest = 0
    streak = 0
    frozen_months = set()
    day = min(days)
    while day <= today:
        month = (day.year, day.month)
        if day in days:
            streak += 1
        elif streak > 0 and month in frozen_months:
            frozen_months.add(month)
        else:
            streak = 0
        longest = max(longest, streak)
        day += timedelta(days = 1)
    return (longest, streak)


# -------- Level 4 --------
# (longest, current) streak of weeks in a row that met the goal.
def weekly_streaks(checkins, resolution, per_week, today):
    days = set()
    today = date.fromisoformat(today)
    for checkin in checkins:
        if checkin[1] == resolution:
            day = date.fromisoformat(checkin[0])
            if day <= today:
                days.add(day)
    weeks = {}
    for day in days:
        monday = day - timedelta(days = day.weekday())
        if monday not in weeks:
            weeks[monday] = 0
        weeks[monday] += 1
    completed_weeks = set()
    for week in weeks:
        if weeks[week] >= per_week:
            completed_weeks.add(week)
    longest = 0
    streak = 0
    previous = None
    for week in sorted(completed_weeks):
        if previous is not None and week == previous + timedelta(weeks = 1):
            streak += 1
        else:
            streak = 1
        longest = max(longest, streak)
        previous = week
    current = 0
    week = today - timedelta(days = today.weekday())
    while week in completed_weeks:
        current += 1
        week -= timedelta(weeks = 1)
    return (longest, current)



# -------- Level 5 --------
# Turn the messy log into check ins. Returns (checkins, bad_lines).
def clean_log(lines, goals, today):
    checkins = []
    bad_lines = []
    today = date.fromisoformat(today)
    
    for line in lines:
        parts = line.split(",")
        if len(parts) != 2:
            bad_lines.append(line)
            continue
        day = parts[0].strip()
        resolution = parts[1].strip()
        if resolution not in goals:
            bad_lines.append(line)
            continue
        if day.lower() == "undo":
            found = False
            for i in range(len(checkins) - 1, -1, -1):
                if checkins[i][1] == resolution:
                    checkins.pop(i)
                    found = True
                    break
            if not found:
                bad_lines.append(line)
            continue
        try:
            if"/" in day:
                month, day_num, year = day.split("/")
                day = date(int(year), int(month), int(day_num))
            else:
                day = date.fromisoformat(day)
        except ValueError:
            bad_lines.append(line)
            continue
        if day > today:
            bad_lines.append(line)
            continue
        checkins.append((day.isoformat(), resolution))
    return (checkins, bad_lines)




# One row per resolution: (resolution, days, longest, current, unit).
def report(lines, goals, today):
    checkins, bad_lines = clean_log(lines, goals, today)
    rows = []
    for resolution in goals:
        days = days_done(checkins, resolution)
        if goals[resolution] == "daily":
            longest, current = freeze_streaks(checkins, resolution, today)
            unit = "days"
        else:
            longest, current = weekly_streaks(checkins, resolution, goals[resolution], today)
            unit = "weeks"
        rows.append((resolution, days, longest, current, unit))
    return rows



if __name__ == "__main__":
    # Try your functions here.
    print(days_done(CHECKINS, "read"))
    print(daily_streaks(CHECKINS, "read", TODAY))
    print(freeze_streaks(CHECKINS, "read", TODAY))
    print(weekly_streaks(CHECKINS, "gym", 3, TODAY))
    print(clean_log(RAW_LOG, GOALS, TODAY))
    print(report(RAW_LOG, GOALS, TODAY))