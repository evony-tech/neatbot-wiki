# ValleyFarming

> **Category:** Goals / Valley Goals  
> **Tags:** `Config Goal`

**Usage:**
- `config valleyfarming:[valley level]`
- `valleyfarming forest_miles desert_miles hill_miles swamp_miles grassland_miles lake_miles`
**Example:**
- `config valleyfarming:10`
- `valleyfarming 5 0 5 0 0 0`

Enabling valley farming will tell the bot you want it to continually attack nearby valleys for extra resources. In the above example, config valleyfarming:10 tells the bot to farm level 10 valleys, and valleyfarming 5 0 5 0 0 0 tells the bot that you want it to farm up to 5 miles for forests and hills, but not farm any of the other types.

If you enable config valleyfarming, but do not specify the types of valleys to farm, the bot will farm valleys of the same resource type as the city, e.g., the bot will farm forests if your city is mostly lumber.

The bot will use any available hero for valleyfarming, unless specified otherwise in ValleyHeroes.

**The default troops used to medal hunt and valley farm:**

|  | Warriors | Scouts | Pikemen | Swordsmen | Cavalry | Archers | Ballistas |
| --- | --- | --- | --- | --- | --- | --- | --- |
| lvl 1 | 0 | 0 | 0 | 0 | 0 | 50 | 0 |
| lvl 2 | 0 | 0 | 0 | 0 | 0 | 100 | 0 |
| lvl 3 | 0 | 0 | 0 | 0 | 0 | 200 | 0 |
| lvl 4 | 1 | 1 | 1 | 1 | 0 | 400 | 0 |
| lvl 5 | 1 | 1 | 1 | 1 | 1 | 1000 | 0 |
| lvl 6 | 1 | 1 | 1 | 1 | 1 | 2000 | 0 |
| lvl 7 | 1 | 1 | 1 | 1 | 1 | 5000 | 0 |
| lvl 8 | 1 | 1 | 1 | 1 | 1 | 10000 | 1 |
| lvl 9 | 1 | 1 | 1 | 1 | 1 | 20000 | 1000 |
| lvl 10 | 1 | 1 | 1 | 1 | 1 | 25000 | 2000  
 |
