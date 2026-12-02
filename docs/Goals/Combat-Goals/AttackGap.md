# AttackGap

> **Category:** Goals / Combat Goals  
> **Tags:** `Config Goal`

**Usage:** `config attackgap:[seconds]`
**Example:** `config attackgap:3`
**Default:** `config attackgap:6`

This goal allows you to instruct the bot how many seconds in between attacking waves constitutes a separate attack for purposes of evasion.

With the example above, the bot will consider all attacks at least 3 seconds apart as separate attacks, and try to evade each of them. If the time between is less, it will evade them together only once.
