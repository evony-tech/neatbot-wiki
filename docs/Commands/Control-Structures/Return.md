# Return

> **Category:** Commands / Control Structures

**Usage:** `return`
**Example:** `return`

Used with *Gosub* at the end of a subroutine to return to the line that called it, and proceed from there.

 . ```
gosub medalfarm
gosub trainarch
gosub upgradecot
loop 0

label medalfarm
attack 123,300 Bubba,Xavier,any t:400,b:400
return
//
label upgradecot
upgrade house
repeat 2
return
//
label trainarch
train arch:2500 Hero
return
```
