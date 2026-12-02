# DistancePolicy

> **Category:** Goals / City Goals  
> **Tags:** `NPC Goals` · `Valley Goals`

**Usage:** `distancepolicy npc_farming / npc_building / medal/valleyfarming / valley_acquisition / map_scanning`
**Example:** `distancepolicy 10 20 5 10 25`
**Default:** `distancepolicy 10 10 10 10 10`

This policy will tell the bot how far, in miles, it may go from your city to perform these actions in order. This number must be a whole number between 5 and 50.   

**Beginning with version 2695**, the maximum limit in miles is 150, rather than 50. 

Distancepolicy supports fractional numbers, ie - 10.5 miles. 

In order the numbers signify the distance for: npc farming, then npc building, then medal or valley farming, then valley acquisition, then map scanning and view distance.
