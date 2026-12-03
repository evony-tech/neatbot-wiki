# TroopBean

> **Category:** Commands / Objects

Troop beans are objects which contain information about troops.

**Property ** | **Type** | **Description **
archer | int | number of archers
ballista | int | number of balls
batteringRam | int | number of rams
carriage | int | number of transports
catapult | int | number of catapults
heavyCavalry | int | number of cataphracts
lightCavalry | int | number of cav
militia | int | number of warriors
peasants | int | number of workers
pikemen | int | number of pikemen
scouter | int | number of scouts
swordsmen | int | number of swordsmen
foodConsumeRate | int | hourly food consumption of this troop bean
typOrder | ? | ???

**Example**

```
echo "the troops currently in the city are eating {city.troop.foodConsumeRate} food per hour."
```

See also: [GetTroops](../../Functions/GetTroops.md), [getAvailableTroop](../../Functions/getAvailableTroop.md)
