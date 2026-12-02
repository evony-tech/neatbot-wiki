# Production

> **Category:** Goals / Resource Goals  
> **Tags:** `City Commands`

**Usage:** `production food% wood% stone% iron%`
**Example:** `production 100 100 100 100`

Production functions as both a goal and script of the same name. It sets the desired city production of resources.

You must use a number between 0 and 100. Troop production may adjust production rates down temporarily if permitted to via the goal config TroopsUsePopMax.

If used as a script, it will also set the corresponding goal to the same values, until the next bot restart.
