# Valley

> **Category:** Goals / Valley Goals  
> **Tags:** `Config Goal`

**Usage:** `config valley:[level]`
**Example:** `config valley:10`

This goal tells the bot to capture valleys for increased resource production in your cities. The bot will automatically know to capture forests for cities with a higher production of lumber, hills for cities with a higher production of iron, deserts for cities with a higher production of stone, and lakes for cities with a higher production of food. You will benefit more from valleys (more than 200k per hour production bonus) in a pure resource city of all lumber or all iron, rather than mixed fields with partial lumber and iron.

If config ValleyMin is present, the bot will use the config *Valley* setting as the maximum level valley to obtain. Using both goals in combination, any time a valley becomes available of a higher level (up to this maximum), the bot will drop the lowest level valley to upgrade to the higher one, until all valleys are of this level.

The bot will use any available hero for valley acquisition, unless specified otherwise in ValleyHeroes.

#### Valley Production Bonus
The following is a table listing the benefits given for each valley type and level.
|  | Grass  
Food | Swamp  
Food | Lake  
Food | Hill  
Iron | Desert  
Stone | Forest  
Lumber |
| --- | --- | --- | --- | --- | --- | --- |
| lvl 1 | 3% | 5% | 8% | 5% | 5% | 5% |
| lvl 2 | 4% | 7% | 11% | 7% | 7% | 7% |
| lvl 3 | 5% | 9% | 14% | 9% | 9% | 9% |
| lvl 4 | 6% | 11% | 17% | 11% | 11% | 11% |
| lvl 5 | 7% | 13% | 20% | 13% | 13% | 13% |
| lvl 6 | 8% | 15% | 23% | 15% | 15% | 15% |
| lvl 7 | 9% | 17% | 26% | 17% | 17% | 17% |
| lvl 8 | 10% | 19% | 29% | 19% | 19% | 19% |
| lvl 9 | 11% | 21% | 32% | 21% | 21% | 21% |
| lvl 10 | 12% | 23% | 35% | 23% | 23% | 23% |
