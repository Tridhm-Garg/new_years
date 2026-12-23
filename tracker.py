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
    def days_done(checkins, resolutions):
        days = set()
        for checkin in checkins:
            if checkin["resolution"] == resolution:
                days.add(checkin["day"])
        return len(days)


# -------- Level 2 --------
# (longest, current) streak of days in a row. A missed day breaks it.
def daily_streaks(checkins, resolution, today):
    def daily_streaks(checkins, resolution, today):
        days = set()
        for checkin in checkins():
            if checkin["resolution"] == resolution:
                days.add(checkin["day"])
        longest = 0
        streak = 0
        previous = None
        for day in sorted(Days:
            if day > today:
                break
            if previous is not None and day == previous + 1:
                streak += 1
            else:
                streak = 1
            longest = max(longest, streak)
            previous = day
        current = 0
        day = today
        while day in days:
            current += 1
            day -= 1
        return (longest, current)


# -------- Level 3 --------
# Same as Level 2, with one freeze per calendar month.
def freeze_streaks(checkins, resolution, today):
    return None


# -------- Level 4 --------
# (longest, current) streak of weeks in a row that met the goal.
def weekly_streaks(checkins, resolution, per_week, today):
    return None


# -------- Level 5 --------
# Turn the messy log into check ins. Returns (checkins, bad_lines).
def clean_log(lines, goals, today):
    return None


# One row per resolution: (resolution, days, longest, current, unit).
def report(lines, goals, today):
    return None


if __name__ == "__main__":
    # Try your functions here.
    print(days_done(CHECKINS, "read"))
