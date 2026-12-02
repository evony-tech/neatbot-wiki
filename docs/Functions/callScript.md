# callScript

> **Category:** Functions

## callScript()
*This function allows you to send a line of script to another city. *

#### Usage:
```
Dummy = cities[x].cityManager.script.callScript("")
```
#### Example:
```
x = 0
Dummy = cities[x].cityManager.script.callScript("echo 'bob'")
```
In this example, the first city (time-stamp of 0) will run the script "Echo 'bob'". If this is run in city that has the same timestamp it will not work.

#### Script inputs:
Scripts can be input into callScript() like so:

```
callScript("renamecity bob")
```
You can also add more lines to the script using: **\n**

```
callScript("levy 1 \n echo city.resource.support")
```
