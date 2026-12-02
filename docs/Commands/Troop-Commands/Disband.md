# Disband

> **Category:** Commands / Troop Commands

**Usage:** `disband troop`
**Example:**
- `disband w:25k`
- `disband /keep w:25k`

Used to disband troops from the city. In the first example above, 25k warriors would be dismissed. 

Starting in version 2962T, you can also tell the bot how many troops of a type to keep rather than disband. In the second example above, the bot would disband all but 25k of its warriors. Troops out of the city at the time (returning, marching, whatever) are counted into the total for purposes of keeping. Troops not listed in the script will not be affected. For example, you will not have any archers disbanded because you told it to disband /keep w:25k.
