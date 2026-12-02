# AbandonFlats

> **Category:** Goals / NPC Goals  
> **Tags:** `Config Goal`

**Usage:** `config abandonflats:[switch]`
**Example:** `config abandonflats:1`
**Default:** `config abandonflats:0`

This goal, combined with AcquireFlats, can instruct the bot to automatically capture, hold, and release flats for maintenance to level them up in order to build npcs of the desired level. With this goal enabled, the bot will attempt to abandon all flats it is currently holding that do not meet the specified level for building as npcs. The bot will abandon flats during the maintenance warning, when it pauses normally, usually around the "5 minute left" mark. Flats abandoned at this time will be recaptured either for building or holding, if AcquireFlats is enabled.
