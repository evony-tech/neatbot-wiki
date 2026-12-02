# HeroString

> **Category:** Scripts

Many places in the bot will allow you to specify heroes. The selection or list of heroes to be used will be referred to as the hero-string in various other places in this wiki.

------
You may list hero names individually, and/or exclude heroes with '!name', and/or include all heroes with 'any' or even use no hero at all with 'none'. For example,

 * __valleyheroes Biggy__ *this would allow only hero Biggy to attack valleys & flats*
 * __npcheroes Smarty,Biggy,any__ *this would allow any hero except Smarty and except Biggy to hit npcs*
 * __npcheroes 10 Biggy,Polly,Smarty__ *this would allow heroes Biggy, Polly, and Smarty to hit npc10s*
 * __reinforce 123,456 any c:100000__ *this would allow you to reinforce 123,456 with cav and any available hero*

------
You may also use advanced filters in hero-strings in the format of hero:filter. The hero name list (or 'any') must be stated first, followed by the filter(s). Any filters listed will apply to the entire line. For example,

 * __valleyheroes any:attack>180__ *this would allow any hero with an attack over 180 to attack valleys & flats*
 * __valleyheroes any:politics<200__ *this would allow any hero with politics under 200 to attack valleys & flats*
 * __npcheroes 8 any:politics=best__ *this would allow the best politics hero to hit npc8s*
 * __npcheroes 5 farmer:attack<200__ *this would allow any hero named Farmer who's attack is under 200 to attack npc5s*
 * __npcheroes 10 any:attack>300,base>60__ *this would allow any attack hero with both an attack over 300 AND a base over 60 to hit npc10s*
 * __attack 111,222 Biggy,any:attack>180 c:99k,s:1k__ *this would attack coordinates 111,222 with any hero over 180 attack other than hero Biggy with 99k cavs, 1k scouts*
 * __attack 111,222 Polly,any:attack<100 w:5k__ *this would attack coordinates 111,222 with any hero under 100 attack other than hero Polly with 5k warriors*

------
If you wish to apply separate filters to separate heroes, use multiple lines. For example,

 * __npcheroes 5 any:base>60__
 * __npcheroes 5 any:attack<300__

The above lines mean that npc5s can be farmed with any hero that has greater than 60 base OR any hero that has less than 300 attack.

------
If you wish to include heroes of specific names regardless of whether they meet the conditional filter for that line, put them on separate lines:

 * __npcheroes 5 bob,fred,joe__
 * __npcheroes 5 any:attack>=60__

The above lines mean that npc5s can be farmed by any hero named "bob", "fred", or "joe", OR any hero with 60+ base.

------
Multiple lines can be concatenated (combined) into a single line with the | symbol. For example,

 * __npcheroes 5 bob,fred,joe|any:attack>=60__

The above line means exactly the same thing as the 2 before it.

 * __npcheroes 5 bob,any:attack>=60__

If you were to instead use the line above, it would mean npc5s can be farmed with any hero that has both the name bob AND has an attack of 60+.

 * __npcheroes 5 any:base>60,attack<300__

With those rules standing, the above line would mean you can farm npc5s with any hero that has both a base higher than 60 AND an attack under 300.

------
All possible filters for use in hero-strings are:

 * attack or att
 * politics or pol
 * intel or int
 * loyalty or loy
 * level or lvl
 * experience or exp
 * points or pts
 * base or bse

All possible comparisons to use in filters are:

 * < (less than)
 * > (greater than)
 * = (equal to)
 * != (not equal to)
 * <> (not equal to)
 * <= (less than or equal to)
 * >= (greater than or equal to)

"Best" and "Worst" can be used in place of values for comparisons, for example:

 * __npcheroes 10 any:attack=best__ *would allow npc10s to be farmed with the best attack hero.*
 * __npcheroes 5 any:attack<best__ *would allow npc5s to be farmed with any hero lower than the best attack hero.*

Stats can be compared to other stats in place of values, for example:

 * __npcheroes 5 any:attack>politics__ *would allow any hero with an attack score greater than its politics score.*
 * __npcheroes 5 any:politics>level__ *would allow any hero with a politics score greater than its level.*

Wildcards can be used for the hero list. * will represent 1 or more characters, ? will represent 1 character. For example,

 * __npcheroes 5 att*:attack>200__ *would allow npc5s to be farmed with any hero over 200 attack that has "att" in its name.*
 * __npcheroes 5 *:base>60__ *would allow npc5s to be farmed with any hero that has a base over 60.*
 * __npcheroes 5 att??int:base>=69__ *would allow npc5s to be farmed with any hero named "att69int," "att70int," etc. who's base is 69+.*

Hero strings cannot consist of only a single number. This is a safety precaution for people blindly replacing older goals of "herofirelimit 100" with "keepheroes 100" and unexpectedly losing a valuable hero. If you use heroes with pure number names, for example "100" you can still *trick* the hero string into accepting it, by adding something more than just that single number.

 * __npcheroes 8 100,100__ This would allow the hero named "100" (or the hero named "100" :P) to farm npc8s.
