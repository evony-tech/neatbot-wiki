# BuildNpc

> **Category:** Goals / NPC Goals  
> **Tags:** `Config Goal`

**Usage:** `config buildnpc:[switch]`
**Example:** `config buildnpc:15`
**Default:** `config buildnpc:0`
**Switch:**
- `0 - Disable buildnpc`
- `1 - Build npcs level 1`
- `2 - Build npcs level 2`
- `3 - Build npcs level 3`
- `4 - Build npcs level 4`
- `5 - Build npcs level 5`
- `10 - Build npcs level 10`
- `15 - Build npcs level 5 & 10`
- `20 - Convert all flats to npcs`

Combined with NpcBuildPolicy, this tells the bot what levels of npcs you wish to have it build for you. The bot will attack open flats of the requested levels using the troops specified in ValleyTroops, or the default if one is not set. The bot will use any available hero for flat acquisition to build npcs on, unless specified otherwise in ValleyHeroes.
