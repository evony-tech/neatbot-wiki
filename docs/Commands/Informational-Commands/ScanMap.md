# ScanMap

> **Category:** Commands / Informational Commands

**Usage:**
- `scanmap location radius`
- `scanmap topLeftCornerCoords bottomRightCornerCoords`
**Example:**
- `scanmap 111,222 30`
- `scanmap 0,0 799,799`

Used to scan an area of the map for use by other search functions. You can use either a central starting point with a radius distance to scan outwards from, OR you can use the top left corner coordinates and bottom right corner coordinates to scan an area in between (the same as ScanRec). 

In the first above example, you would scan in a 30 mile radius from the central point at 111,222. In the second above example, you would scan the map from 0,0 (top left corner) to 799,799 (bottom right corner) which would be the entire map.

To scan a specific state, you can use the following coordinates:

```
//Friesland
scanmap 0,0 199,199
//Saxony
scanmap 200,0 399,199
//North March
scanmap 400,0 599,199
//Bohemia
scanmap 600,0 799,199
//Lower Lorraine
scanmap 0,200 199,399
//Franconia
scanmap 200,200 399,399
//Thuringia
scanmap 400,200 599,399
//Moravia
scanmap 600,200 799,399
//Upper Lorraine
scanmap 0,400 199,599
//Swabia
scanmap 200,400 399,599
//Bavaria
scanmap 400,400 599,599
//Carinthia
scanmap 600,400 799,599
//Burgundy
scanmap 0,600 199,799
//Lombardy
scanmap 200,600 399,799
//Tuscany
scanmap 400,600 599,799
//Romagna
scanmap 600,600 799,799
```
