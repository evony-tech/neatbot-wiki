# Hunting

> **Category:** Goals / Valley Goals  
> **Tags:** `Config Goal`

**Usage:** `config hunting:[switch]`
**Example:** `config hunting:5`
**Default:** `config hunting:0`
**Switch:**
- `0 Do not hunt for medals`
- `1 Hunt for medals in level 2 to 3 valleys`
- `2 Hunt for medals in level 4 to 6 valleys`
- `3 Hunt for medals in level 7 to 9 valleys`
- `4 Hunt for medals in level 9 & 10 valleys`
- `5 Hunt for medals in level 10 valleys only`
- `6 Hunt for medals in level 6 valleys`
- `7 Hunt for medals in level 7 valleys`
- `8 Hunt for medals in level 8 valleys`
- `9 Hunt for medals in level 9 valleys`
- `10 Hunt for medals in level 10 valleys only`

By enabling this goal, the bot is instructed to farm the appropriate levels of valleys for medals. The bot will abandon 1 or more of your valleys to free up slots to hunt with. The bot hunts for medals via the catch & release method - capturing a valley and abandoning it before the next attack lands. The bot will use the specified ValleyTroops for medal hunting, or the default if not set. 

The nearest valley of the right level that is within the maximum miles for medal farming as set in DistancePolicy will be used, unless specified otherwise with HuntingPos or HuntingType.

The bot will use any available hero for hunting, unless specified otherwise in ValleyHeroes.

**The default troops used to medal hunt and valley farm:**

|  | Warriors | Scouts | Pikemen | Swordsmen | Cavalry | Archers | Ballistas |
| --- | --- | --- | --- | --- | --- | --- | --- |
| lvl 1 | 0 | 0 | 0 | 0 | 0 | 50 | 0 |
| lvl 2 | 0 | 0 | 0 | 0 | 0 | 100 | 0 |
| lvl 3 | 0 | 0 | 0 | 0 | 0 | 200 | 0 |
| lvl 4 | 1 | 0 | 1 | 1 | 0 | 400 | 0 |
| lvl 5 | 1 | 0 | 1 | 1 | 1 | 1000 | 0 |
| lvl 6 | 1 | 0 | 1 | 1 | 1 | 2000 | 0 |
| lvl 7 | 1 | 0 | 1 | 1 | 1 | 5000 | 0 |
| lvl 8 | 1 | 0 | 1 | 1 | 1 | 10000 | 1 |
| lvl 9 | 1 | 0 | 1 | 1 | 1 | 20000 | 1000 |
| lvl 10 | 1 | 0 | 1 | 1 | 1 | 25000 | 2000  
 |
