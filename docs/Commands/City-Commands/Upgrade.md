# Upgrade

> **Category:** Commands / City Commands

**Usage:** `upgrade buildingtype levelX`
**Example:**
- `upgrade cottage`
- `upgrade barrack level8`
- `upgrade farm lowestlevel`

Upgrades an existing building.

In order to create a level 10 building, which requires the use of a Michaelangelo Script, you must first have a building currently at level 9, a Script in your items, and you must specify level9 in the upgrade command.

The script:

 . ```
upgrade iron
repeat
```

Would only build all your iron mines to level 9 and stop. To create a level 10 building, you must specify:

 . ```
upgrade iron level9
```

### Building Policies
Building Policies are for defining arguments of level, in such, these are the building policies that can be used for the label levelX listed in the syntax usage of each construction command. (Currently, there are no options for the create command, it defaults to the first available “lot” to create a building): levelX whereas you input a desired level between 1 and 10 (IE level1; level5) with no space Used with upgrade command Used with demo command

lowestlevel whereas you input the desired “up to that” level in place of X (optional). This policy selects buildings that are the lowest levels to perform the argued command (IE upgrade cottage !lowestlevel) (must have space) Used with upgrade command Used with demo command

highestlevel whereas you input the desired “up to that” level in place of X (optional). This policy selects buildings that are the highest levels to perform the argued command (IE demo cottage !highestlevel) (must have space)

Used with upgrade command Used with demo command

X Optional augment for policy arguments, it allows to specify a level to be equal to or greater than/less than the desired level to be upgraded or demolished. level level10 will demo to level 9, it will upgrade to level 10 using a mich script

Level specification now has abbreviations, you can now use hi for highestlevel, lo for lowest level and le for level.

Using highestlevel or level10 arguments will utilize a mich script when used with the upgrade command. The only way to demolish a level 10 building is to use highestlevel or level9
