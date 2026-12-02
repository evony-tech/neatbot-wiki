# HeroFireLimit

> **Category:** Goals / Hero Goals

**Usage:** `herofirelimit [level]`
**Example:** `herofirelimit 70`
**Default:** `none, use KeepHeroes instead`

This directive will tell the bot not to automatically fire any hero of the **level** specified. When not set, the default level to keep is 50.

This goal has been deprecated. Please use KeepHeroes instead. If you have this goal in use, the bot will automatically treat it as the Keepheroes internally. For example:

*herofirelimit 100* will be treated as *keepheroes any:level>=100*
