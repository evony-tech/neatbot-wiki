# SpamHeroes

> **Category:** Goals / Hero Goals

**Usage:** `spamheroes hero-string`
**Default:** `spamheroes any:base<=69,level<50`
**Example:** `spamheroes hero-string`

This directive will tell the bot which heroes it may or may not use with LoyaltyAttack or SpamAttack.

See HeroString for details on how to set up the hero-string for this goal.

When running this command from the script window instead of as a goal, you can use the \reset switch to clear all spamheroes in memory, either from scripts or goals. For example: *spamheroes /reset*. Note that clearing via script will only last until the bot is restarted, unless the script is ran each restart, or the goals are cleared as well.
