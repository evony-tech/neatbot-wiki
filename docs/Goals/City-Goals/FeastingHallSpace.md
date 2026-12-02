# FeastingHallSpace

> **Category:** Goals / City Goals  
> **Tags:** `Config Goal` · `Hero Goals`

**Usage:** `config feastinghallspace:[spaces]`
**Example:** `config feastinghallspace:1`
**Default:** `config feastinghallspace:0`

This goal tells the bot how many slots empty you want in your feasting hall in regards to automatic hero hiring. One space is reserved by the bot for the TrainingHero regardless of this goal. 

As an example, if you set config feastinghallspace:4 the bot will stop hiring new heroes when there are 4 spaces plus 1 for the traininghero. 

It is important to note the bot does not automatically hire heroes just because this goal is set. You must still use another goal, e.g. FastHero, if you want the bot to hire them.
