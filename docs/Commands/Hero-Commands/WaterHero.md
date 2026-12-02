# WaterHero

> **Category:** Commands / Hero Commands

**Usage:** `waterhero heroName`
**Example:**
- `waterhero BigGuy`
- `waterhero Smarty /heropoints="att"`

Used to apply holy water to a hero in the feasting hall. After the hero is watered, points will be reassigned automatically to the highest stat.

**The following feature is available starting in NeatBot 3354T**

You can also opt to water a hero into another type of hero, ie - take your politics hero to attack so that it can hit npc10s. The /heropoints switch will allow you to do this. The rules for the /heropoints switch are the same as for the HeroPoints goal. In the above example, you could water your (for instance) intel hero named Smarty and assign all points into attack. Here are some more examples:

 .```
// reassign all points to attack attribute
waterhero billybob /heropoints="att"

// increase both politics to 300 and intel to 100 (pro-rate if there is not enough points); then add the remaining points to attack attribute
waterhero Robert1 /heropoints="pol:300,int:100 att"

// increase politics to 300; increase intel to 100; add the remaining points to attack attribute
waterhero Robert2 /heropoints="pol:300 int:100 att"
```
