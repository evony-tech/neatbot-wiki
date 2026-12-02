# Goto

> **Category:** Commands / Control Structures

**Usage:** `goto label`
**Example:** `goto thirdLabel`

Allows you to jump to any label, anywhere in the script and then continue on down the script line by line as normal (or until it reaches another command to force it to jump elsewhere again).

In the following example, the bot will read the first line and echo the first message following it, then jump to the third label and echo that message, then jump to the second label and echo that message twice, and then for lack of another jump it will continue down the script to the third label again, echo that message, then jump back to the second label again... thus entering an endless loop of the second and third labels.

 . ```
label firstLabel
1: echo "This is label 1's stuff"
2: goto thirdLabel
label secondLabel
3: echo "This is label 2's stuff"
4: repeat 2
label thirdLabel
5: echo "This is label 3's stuff"
6: goto secondLabel
```

This produces the following results in the bot:

 . ```
16:53:21 This is label 1's stuff
16:53:25 This is label 3's stuff
16:53:29 This is label 2's stuff
16:53:33 This is label 2's stuff
16:53:39 This is label 3's stuff
16:53:41 This is label 2's stuff
16:53:43 This is label 2's stuff
16:53:46 This is label 3's stuff
16:53:48 This is label 2's stuff
16:53:50 This is label 2's stuff
16:53:53 This is label 3's stuff
16:53:55 This is label 2's stuff
16:53:57 This is label 2's stuff
16:54:00 This is label 3's stuff
(etc. etc. forever)
```
