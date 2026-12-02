# Training

> **Category:** Goals / Hero Goals  
> **Tags:** `Config Goal` · `NPC Goals`

**Usage:** `config training:[switch]`
**Example:** `config training:1`
**Switch:**
- `0 = off`
- `1 = farm hourly, with transports`
- `2 = farm hourly, without transports`

By default, when configured to hit npcs, the bot will only hit them each every 8 hours. With this config enabled and once npclimit is reached, the bot will hit npcs every 1 hour instead to level your heroes faster.

If you wish to avoid going too far over your npclimit in food, you can instruct the bot to attack the npcs without transports by setting it to 2 instead, i.e., config training:2.
