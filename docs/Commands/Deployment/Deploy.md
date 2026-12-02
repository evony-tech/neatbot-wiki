# Deploy

> **Category:** Commands / Deployment

**Usage:** `deploy march-type xxx,yyy hero-string troop:xxx resource:xxx hh:mm:ss (or @:hh:mm 24hr clock time)`
**Example:** `deploy reinforce 111,222 none w:25000 f:100000 1:30:00`
**March Types:**
- `at - Attack`
- `bu - Build City`
- `re - Reinforce`
- `sc -Scout`
**Resource Types:**
- `f - food`
- `w - wood`
- `s - stone`
- `i - iron`
- `g - gold`

This is a generic command where any of the other marching commands can be used. See HeroString for details on how to setup the hero string for this script.

Time can be expressed in hh:mm:ss or in local time when prefaced with @: so @:3:37 would sleep until 3:37 AM local time. When using @: the time must be specified in 24 hour time.

Resources and time are optional parameters.
