# SchedulePolicy

> **Category:** Goals / General Goals

**Usage:** `schedulepolicy start_time end_time [start_time end_time start_time end_time]`
**Example:**
- `schedulepolicy 06:00 12:00`
- `schedulepolicy 06:00 12:00 17:00 23:00`

This policy will tell the bot to start and stop performing actions during certain times of the day.

In the first example above, the bot would run from 6AM to 12 noon, and stop the rest of the time.

In the second example above, the bot would run from 6AM to 12 noon, stop, then run again from 5PM to 11PM.
