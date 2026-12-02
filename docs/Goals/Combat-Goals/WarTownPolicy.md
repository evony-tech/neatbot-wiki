# WarTownPolicy

> **Category:** Goals / Combat Goals

**Usage:** `wartownpolicy start_time end_time [start_time end_time start_time end_time]`
**Example:** `wartownpolicy 06:00 12:00`

This policy will tell the bot to cease attacks on npcs, valleys, etc., and keep all resource and troop transport missions home in preparation of war at a set schedule. In the example above, the bot would halt all farming attacks and troop/resource transport missions from 6 to 12, and perform as normal the rest of the time. You can add multiple start and end times to this policy, e.g., wartownpolicy 06:00 12:00 5:00 23:00. This policy may be wise to use in conjunction with SchedulePolicy so that you can ensure your farm runs are completed and home (and therefore troops healed) before the bot shuts down at a set schedule.

Note: This policy has no effect unless *config wartown:1 or config wartown:2* is set.
