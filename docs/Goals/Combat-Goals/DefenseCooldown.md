# DefenseCooldown

> **Category:** Goals / Combat Goals  
> **Tags:** `Config Goal`

**Usage:** `config defensecooldown:[minutes]`
**Example:** `config defensecooldown:10`
**Default:** `config defensecooldown:30`

This goal allows you to instruct how long after an attack hits you - or is recalled - for the bot to consider you still "under attack". 

Junk attacks will not trigger defensecooldown to start. 

The bot uses the defensecooldown period for a number of things, one is to keep the embassy open when using *config Embassy:2*. Another is for the DefensePolicy goal's switches such as autotruce or autospeech.
