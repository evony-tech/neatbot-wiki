# Stop

> **Category:** Commands / Control Structures

**Usage:** `stop`
**Example:** `stop`

Allows you to pause a script at that line, so you can manually resume it afterward. 
Prior to NeatBot version 3165T, the Stop command functioned exactly the same as *End* and would actually "stop" the script..

```
// Example way to use Stop in a script
...
...
if $error goto stop
echo "We have no errors and will continue."
...
...
end

label stop
echo "We had an error. The script will now pause so you can review the error. Please manually resume after reviewing."
stop
...
...
```
