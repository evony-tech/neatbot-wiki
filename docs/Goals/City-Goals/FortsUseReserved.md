# FortsUseReserved

> **Category:** Goals / City Goals  
> **Tags:** `Config Goal`

**Usage:** `config fortsusereserved:[switch]`
**Example:** `config fortsusereserved:1`
**Default:** `config fortsusereserved:0`
**Switch:**
- `1 = 100%`
- `0.5 = 50%`
- `etc.`

By default, the bot will attempt keep 1 day's worth of food in each city. The bot will not queue wall defenses if doing so would bring it under this amount of days. You can override this behavior and allow it to continue to queue new fortifications by enabling this goal.

```
**WARNING**

Enabling this without knowing what you're doing could cause the bot to send your city into refuge!
```
