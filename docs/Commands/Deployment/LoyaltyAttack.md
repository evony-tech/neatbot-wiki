# LoyaltyAttack

> **Category:** Commands / Deployment

**Usage:** `loyaltyattack xxx,yyy troopstring [or cavalry amount]`
**Example:**
- `loyaltyattack 111,222 s:100,c:5k`
- `loyaltyattack 111,222 3000`

Used to spam loyalty down on a target every 30 seconds, and if an attack fails recall all waves (including attack waves sent from other towns). Loyaltyattack stops attack when loyalty is at 7.

In the first above example, the bot will repeatedly send waves of 100 scouts, 5k cavalry to 111,222 until it is 7 or lower loyalty or an attack fails. In the second example, it is using the older style which will send only cavalry (in this case 3000 of them) until it is 7 or lower loyalty or an attack fails. If no number of cavalry or troop string is specified, the **default** is 500 cavalry.

It is important to note that the bot will use only heroes defined as SpamHeroes for Loyaltyattacks. If you have none defined, it will use the default of any hero below lvl 50 with a base of 69 or lower.

To cancel a loyaltyattack in progress, use EndLoyaltyAttack.
