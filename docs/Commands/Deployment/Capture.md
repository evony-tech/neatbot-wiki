# Capture

> **Category:** Commands / Deployment

**Usage:** `capture xxx,yyy troopstring [or cav amount]`
**Example:**
- `capture 111,222 s:100,c:5k`
- `capture 111,222 3000`

Used to spam loyalty down on a target every 30 seconds, and if an attack fails recall all waves (including attack waves sent from other towns). Capture stops attacks when the city is conquered.

In the first above example, the bot will repeatedly send waves of 100 scouts, 5k cavalry to 111,222 until it is captured or an attack fails. In the second example, it is using the older style which will send only cavalry (in this case 3000 of them) until it is captured or an attack fails. If no number of cavalry or troop string is specified, the **default** is 500 cavalry.

It is important to note that the bot will use only heroes defined as SpamHeroes for Capture. If you have none defined, it will use the default of any hero below lvl 50 with a base of 69 or lower.

To cancel a Capture in progress, use EndLoyaltyAttack.
