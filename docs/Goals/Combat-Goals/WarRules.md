# WarRules

> **Category:** Goals / Combat Goals  
> **Tags:** `Config Goal`

**Usage:** `config warrules:[minutes]`
**Example:** `config warrules:1`

Activating this goal will send a message in alliance chat to your alliance giving them minimal information regarding an incoming attack on your city.

When the first non-junk attack is sent, the bot will send the message to alliance chat. It will send updates with changes in attacks or new attacks every X minutes as specified in the goal. If no new attacks are added, or current attacks are not changed, then it will only send a reminder every X*5 minutes as specified in the goal.
