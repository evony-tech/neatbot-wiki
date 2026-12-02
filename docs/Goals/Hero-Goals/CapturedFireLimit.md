# CapturedFireLimit

> **Category:** Goals / Hero Goals

**Usage:** `capturedfirelimit [level]`
**Example:** `capturedfirelimit 100`
**Default:** `none, use KeepCapturedHeroes instead`

This directive will tell the bot not to automatically fire any captured hero of the level specified.

 1. You have *config hero* set to something other than 0 (e.g., config hero:1) ...** AND**
 1. You have a captured hero of a level below the capturedfirelimit ... **AND**
 1. The captured hero is the lowest attack ... **OR** ... The feasting hall is full and the TrainingHero is not in the city.

This goal has been deprecated. Please use KeepCapturedHeroes instead. If you have this goal in use, the bot will automatically treat it as the keepcapturedheroes internally. For example:

*capturedfirelimit 100* will be treated as *keepcapturedheroes any:level>=100*
