# ResetPlayer

> **Category:** Commands / Account Commands

**Usage:** `resetplayer { unlockcode:"IReallyWantToDeleteThisAccount"[, player:"name", city:"cityname", flag:"flag", sex:[0 or 1], zone:"state-name" ]}`
**Example:**
- `resetplayer { unlockcode:"IReallyWantToDeleteThisAccount", player:"NeatRox", city:"MyCity", flag:"NEAT", sex:0, zone:"Romagna", runscript:"SomeScript.txt" }`
- `resetplayer { unlockcode:"IReallyWantToDeleteThisAccount", player:null }`

Allows you to reset the current lord or lady and restart with a new one using the optional given information. The only required parameter of the resetplayer command is the unlock code. 

If a new lord name, gender, etc. are not supplied, the bot will try to recreate them using the previous information. If you don't want a new lord created then you can use player:null or player:"" and the bot will reset and close instead.

The "IReallyWantToDeleteThisAccount" unlock code is the unlock code. You don't replace this with the password or something else. Use it exactly like that.

```
**WARNING**

Please note there is no second chances with this command. If you reset your account and then change your mind, it's gone. The bot cannot - and Evony most likely will not - undo your action.
```
