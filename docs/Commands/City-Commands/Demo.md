# Demo

> **Category:** Commands / City Commands

**Usage:** `demo buildingtype [policy] [@positionId]`
**Example:**
- `demo cottage`
- `demo forge level10`
- `demo s highestlevel`
- `demo /dynamite ws`
- `demo any @15`
**Building Types:**
- `academy - a`
- `barrack - b`
- `beacon tower - be`
- `cottage - c`
- `embassy - e`
- `feasting hall - fh`
- `forge - fo`
- `farm - f`
- `sawmill - s`
- `quarry - q`
- `iron mine - i`
- `inn - inn`
- `market - m`
- `rally spot - r`
- `relief station - rs`
- `stable - st`
- `town hall - t`
- `wall - w`
- `warehouse - wh`
- `workshop - ws`

The demo command will demolish a building by one level at a time. It is important to note that you must specifically order the demolition of a level 10 building, either by using the *level10* argument or *highestlevel 10*. As with the *Upgrade* command, Demo will not do anything to a level 10 building otherwise. 

You may specify the location of a building to demo with @. For example *demo b @20* would demolish one level of the barrack at position 20 in the city, while *demo any @20* would demolish one level of any building at position 20. See below for position ids.

You may also use dynamite with the Demo command. Just add the /dynamite flag to your demo command. For example *demo /dynamite fo* would use dynamite to completely demolish the forge, while *demo /dynamite any @13* would use dynamite to completely demolish any building at position 13.  See below for position ids.

 . ```
demo c level10
repeat 5
demo c
repeat 45
```

The above example will demo 5 cottages to level 9, then proceed by demo'ing these cottages completely to 0. Another way of doing this is using the highest/lowestlevel building arguments, and making sure that your repeat command only repeats enough times to accommodate 5 level 10 cottages.

### Building Policies
Building Policies are for defining arguments of level, in such, these are the building policies that can be used for the label levelX listed in the syntax usage of each construction command. (Currently, there are no options for the create command, it defaults to the first available “lot” to create a building): levelX whereas you input a desired level between 1 and 10 (IE level1; level5) with no space Used with upgrade command Used with demo command

lowestlevel whereas you input the desired “up to that” level in place of X (optional). This policy selects buildings that are the lowest levels to perform the argued command (IE upgrade cottage !lowestlevel) (must have space) Used with upgrade command Used with demo command

highestlevel whereas you input the desired “up to that” level in place of X (optional). This policy selects buildings that are the highest levels to perform the argued command (IE demo cottage !highestlevel) (must have space)

Used with upgrade command Used with demo command

X Optional augment for policy arguments, it allows to specify a level to be equal to or greater than/less than the desired level to be upgraded or demolished. level level10 will demo to level 9, it will upgrade to level 10 using a mich script

Level specification now has abbreviations, you can now use hi for highestlevel, lo for lowest level and le for level.

Using highestlevel or level10 arguments will utilize a mich script when used with the upgrade command. The only way to demolish a level 10 building is to use highestlevel or level10

Position IDs are as follows:

![](../../../assets/commands-city-commands-create-1.png) ![](../../../assets/commands-city-commands-create-2.png)
