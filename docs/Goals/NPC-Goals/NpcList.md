# NpcList

> **Category:** Goals / NPC Goals

**Usage:** `npclist [level] npc1 npc2 npc3 [...] npcX`
**Example:**
- `npclist 5 111,222 111,333 111,444 111,555`
- `npclist 8 111,202 111,303 111,404 111,505`
**Default:** `none`

By default, the bot will find and farm npcs on its own of the level you specify via the config npc goal. However, you may sometimes wish to restrict your bot to only farm specific npcs. You can do so with this directive.

By listing the coordinates of every npc you wish the bot to farm, you can restrict its farming. In the example above, the bot will farm level level 5 npcs at the specified coordinates, and level 8 npcs at the other specified coordinates. Details on how the bot prioritizes which npcs to farm with the various available settings can be found *here*.
