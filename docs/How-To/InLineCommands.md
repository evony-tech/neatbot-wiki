# InLineCommands

> **Category:** How-To

The Command Line is on the lower right of the screen. This is where you can enter the following in-line commands, or select from the scrolling list. The *Command* tab must be selected to enable the command line. All in-line commands are proceeded by the back-slash ( \ ) key. Selecting a different tab allows you to chat from the command line. 

You can also use these via script using *Command*.

### Accept
**Usage:** `accept name`
**Example:** `\accept NewGuy`

Accepts an application for your alliance. Officer or higher rank is required.

### Alliance
**Usage:** `alliance name`
**Example:** `\alliance TuffGuys`

View an alliance's introduction, host, founder, number of members, and total prestige.

### Applicants
**Usage:** `applicants`
**Example:** `\applicants`

Usable by officer or higher. Will get a list of players that have applied to join the alliance. Use \accept Name afterwards to allow them in.

### Apply
**Usage:** `apply alliance_name`
**Example:** `\apply TuffGuys`

Put an application in to join an alliance.

### ArmyReport
**Usage:** `armyreport [optional page]`
**Example:** `\armyreport 2`

Views the specified page number of your army reports, or page 1 if none specified. The display is as follows:

 . ```
17:10:11  Page: 1/1
17:10:23  ATT Attack Reports on Sun May 22 2011 02:44:54 PM from MyCit(111,222) to Barbarian's city(111,223)
17:10:23  Info: The Loyalty of this city is 88.
17:10:23  attackers: t:0/400, b:0/550
17:10:23  defenders: rl:0/750, at:1250/1250, w:750/750, p:1000/1000, sw:350/350, a:250/250, c:200/200, tr:0/3750, ab:0/1875
```

### CreateAlliance
**Usage:** `createalliance alliancename`
**Example:** `\createalliance NeatBotRox`

This command will allow you to create an alliance. All the normal Evony rules would apply of course.. level 2 embassy, not in ally, etc.

### Declare
**Usage:** `declare alliancename red/blue/grey/none`
**Example:**
- `\declare BadAlly red`
- `\declare NiceAlly blue`

This command will allow a Vicehost or Host to set diplomatic relations with another alliance.

### Expel / Eject
**Usage:**
- `expel name`
- `eject name`
**Example:**
- `\expel BadMember`
- `\eject BadMember`

This command will allow a Presbyter or higher to remove a member from the alliance. Both eject and expel may be used.

### Holiday
**Usage:** `holiday [/autoextend] [/exit] [days]`
**Example:**
- `\holiday /autoextend`
- `\holiday /exit`
- `\holiday 3`

This command will allow a user to holiday his or her account. You can add /autoextend to have holiday automatically continued each expiration until coins run out or you use the /exit switch. Giving a number after the holiday command will holiday for exactly that many days. 

### Invite
**Usage:** `invite name`
**Example:** `\invite NewMember`

This command will allow an Officer or higher to invite a member to the alliance.

### Invites
**Usage:** `invites`
**Example:** `\invites`

This command will allow an Officer or higher to list the pending invitations to the alliance.

### Join
**Usage:** `join AllyName`
**Example:** `\join TuffGuys`

This command will allow you to accept an invitation and join an alliance.

### ListAllHeroes
**Usage:** `listallheroes`
**Example:** `listallheroes`

This command will echo all of the account's hero names, stats, etc. in a CSV format into the main log window.

### ListCastles
**Usage:** `listcastles coords coords [maxtowns] [min_prestige]`
**Example:**
- `\listcastles 101,100 110,105`
- `\listcastles 101,100 110,105 30`
- `\listcastles 101,100 110,105 30 2000000`

This command allows you to search for castles. In the 1st example, the bot would display all towns between 101,100 and 110,105. In the 2nd example, the bot would display up to 30 towns between 101,100 and 110,105. In the 3rd example, the bot would display up to 30 towns with at least 2mil prestige between 101,100 and 110,105.

### ListMail
**Usage:** `listmail [optional page #]`
**Example:** `\listmail 2`

Displays the specified page of mail. Displays the 1st page of the mail if no page number is given.

 . ```
23:23:16  Command: listmail 2
23:23:16  Page: 2/6
23:23:19  [10123:MyFriend>Botter] hello on Mon May 23 2011@04:42:17 PM
hiya, just reminding you I'll be holidaying this week
23:23:25  [10123:SomeHost>Botter] Can we Talk? on Mon May 23 2011@12:11:41 PM
I am SomeHost of alliance TuffGuys. I'd like to discuss an alliance.
Can we talk!
23:23:27  [10123:SomeWeirdo>Botter] hrm on Mon May 23 2011@10:40:39 AM
Married then?
23:23:29  [10123:SomeWeirdo>Botter] hello there on Mon May 23 2011@10:32:02 AM
Are u single?
```

### ListSentMail
**Usage:** `listsentmail [optional page #]`
**Example:** `\listsentmail 2`

Displays the specified page of your outbox. Displays the 1st page of the outbox if no page number is given.

 . ```
23:27:38  Command: listsentmail
23:27:38  Page: 1/123
23:27:42  [10123:Botter>MyFriend] Reply:hello on Mon May 23 2011@09:11:09 PM
have a good holiday!
23:27:42  [10123:Botter>SomeHost] Reply:Can We Talk? on Mon May 23 2011@09:10:06 PM
Not interested
23:27:45  [10123:Botter>SomeWeirdo] Reply:hello there on Mon May 23 2011@06:48:43 PM
go away...
```

### ListSystemMail
**Usage:** `listsystemmail [optional page #]`
**Example:** `\listsystemmail 2`

Displays the specified page of your system mail. Displays the 1st page of system mail if no page number is given.

 . ```
23:31:27  Command: listsystemmail
23:31:27  Page: 1/1
23:31:29  [10123:Sytem>Botter] Resetting the $5 for 250 cents worth? WOW! Check this out! on Mon May 23 2011@10:41:49 PM
Greetings Lords and Ladies of Evony!

Blah blah blah.
```

### Loc
**Usage:** `loc coords`
**Example:** `\loc 111,222`

Displays information about a certain coordinate.

 . ```
23:33:07  Command: loc 111,222
23:33:11  Location: 111,222: NPC 5(111,222) peace, Barbarian's city LOWER LORRAINE, belongs to none
```

### Mail
**Usage:** `mail name subject content`
**Example:** `\mail MyFriend holiday have a good holiday!`

Sends a mail to the specified person. In the example above, I would send a mail to MyFriend with the subject "holiday" and the contents of the mail reading "have a good holiday!"

### Members
**Usage:** `members`
**Example:** `\members`

List the members in your alliance.

 . ```
23:40:41  Command: members
23:40:41  Alliance members:
23:40:41   Member1 Member pres: 2827841 last: Mon May 23 2011 11:30:01 PM
23:40:41   Member2 Presbyter pres: 13632813 last: Mon May 23 2011 11:30:50 PM
23:40:41   Member3 Member pres: 3266061 last: Mon May 23 2011 11:30:21 PM
23:40:41   Member4 Member pres: 9828232 last: Mon May 23 2011 11:30:16 PM
23:40:41   Member5 Officer pres: 4304876 last: Mon May 23 2011 11:28:43 PM
23:40:41   Member6 Member pres: 1756597 last: Mon May 23 2011 11:27:06 PM
```

### QuickArmyReport
**Usage:** `quickarmyreport [optional page #]`
**Example:** `\quickarmyreport 2`

Displays your army report headers from the specified page. If no page is given, page 1 will be displayed.

 . ```
23:47:48  Command: quickarmyreport
23:47:48  Page: 1/1
23:47:48  [10612]ATT Attack Reports from ACity(111,111) to Barbarian's city(111,112) on Mon May 23 2011 09:27:33 PM
23:47:48  [10634]ATT Attack Reports from AnotherCity(111,222) to Barbarian's city(111,223) on Mon May 23 2011 09:02:48 PM
23:47:48  [10656]ATT Attack Reports from MYCity(111,333) to Barbarian's city(111,334) on Mon May 23 2011 04:27:04 PM
```

### QuitAlliance
**Usage:** `quitalliance`
**Example:** `\quitalliance`

Quit your alliance.

### ReadReport
**Usage:** `readreport reportid`
**Example:** `\readreport 10565`

Displays a URL link and summary of the results of a specific battle report. Report ID's can be obtained via \quickarmyreport.

 . ```
23:51:32  Command: readreport 10656
23:51:33  ATT Attack Reports on Mon May 23 2011 04:27:04 PM from MyCity(111,333) to Barbarian's city(111,334)
23:51:33  Info: The Loyalty of this city is 88.
23:51:33  attackers: wo:2000/2000, w:2000/2000, s:2812/4000, a:4143/90000, t:0/2000
23:51:33  defenders: rl:2200/2200, at:3666/3666, dt:1375/1375, w:400000/400000, tr:8030/11000, ab:0/5500
```

### Resign
**Usage:** `resign`
**Example:** `\resign`

Resigns position in the alliance, setting yourself to a regular member.

### SearchAlliances
**Usage:** `searchalliances alliancename|* [members|prestige|honor] [page]`
**Example:** `\searchalliances * prestige 10`

Displays a list of all alliances in stats within the given parameters. In the example above, it will display all alliances on page 10 of stats, ie - alliances with rank 91-100.

### SearchCastle
**Usage:** `cityname|nickname`
**Example:**
- `\searchcastle TuffGuys`
- `\searchcastle MyCity`
- `\searchcastle Bob`

Displays a list of all castles owned by the specified alliance, or all with the specified city name, or all with the specified owner... within the map scan radius.

 . ```
1st Example:
23:56:58 Command: searchcastle TuffGuys
23:56:58 ===search castle for TuffGuys===
23:56:58 Coords, State, Distance, Castle, Owner, Alliance, Prestige, Honor
23:56:58 Castle 10(111,222), peace, 0 miles, MyCity, Botter TuffGuys, pres 14997337, honor 212942
23:56:58 Castle 10(111,333), peace, 0 miles, ACity, Botter TuffGuys, pres 14997337, honor 212942
23:56:58 Castle 10(111,444), peace, 0 miles, OtherCity, Botter TuffGuys, pres 14997337, honor 212942
23:56:58 ===end search===

2nd Example:
00:00:43 Command: searchcastle MyCity
00:00:43 ===search castle for MyCity===
00:00:43 Coords, State, Distance, Castle, Owner, Alliance, Prestige, Honor
00:00:43 Castle 10(111,222), peace, 0 miles, MyCity, Botter TuffGuys, pres 14997337, honor 212942
00:00:43 ===end search===

3rd Example:
00:01:57 Command: searchcastle Bob
00:01:57 ===search castle for Bob===
00:01:57 Coords, State, Distance, Castle, Owner, Alliance, Prestige, Honor
00:01:57 ===end search===
```

### SearchEnemies
**Usage:** `searchenemies maximum_results`
**Example:** `\searchenemies 25`

Displays a list of enemy castles within the mapscan radius, up to the specified max results.

 . ```
00:03:47  Command: searchenemies 1
00:03:47  ===Enemy castles===
00:03:47  Coords, State, Distance, Castle, Owner, Alliance, Prestige, Honor
00:03:47  Castle 10(222,111), peace, 5.09 miles, HisCity, BadGuy SomeReds, pres 5026954, honor 3392049
00:03:47  ===end search===
```

### SearchHeroes
**Usage:** `searchheroes heroname|* lvl/atk/pol/int [page]`
**Example:** `\searchheroes * atk 1`

Displays a list of heroes from Stats matching the hero name (or any) sorted by either lvl, atk, pol, or int. It will list page 1 of your query, or if given an optional page number it will list that page instead.

 . ```
16:54:31 Command: searchheroes * atk 100
16:54:31 Page 100 of 8782 Pages
"Rank","Name","Owner","Level","Atk","Int","Pol"
"991","virgatt","Lemsip","157","224","14","63"
"992","ABuch79","Noobei","145","224","26","49"
"993","Charlotte","Spartans","155","224","50","28"
"994","A7750","RetNav","102","224","50","12"
"995","Crystal","ELKaBong","156","224","8","31"
"996","Dana","Trophy","156","224","17","18"
"997","Nasty","Schakle","114","224","23","53"
"998","William","ScoreOne","161","224","37","40"
"999","Bess","LordofSith","156","224","11","52"
"1000","Lindsay","Otoole2","117","224","42","22"
```

### SetHost
**Usage:** `sethost new_host`
**Example:** `\sethost NewLeader`

Sets a new alliance host.

### SetMember
**Usage:** `setmember member_name`
**Example:** `\setmember BillyJoe`

Demotes from officer or higher rank, back to member rank.

### SetOfficer
**Usage:** `setofficer member_name`
**Example:** `\setmember BillyJoe`

Sets member to officer rank.

### SetPresbyter
**Usage:** `setpresbyter member_name`
**Example:** `\setpresbyter BillyJoe`

Sets member to presbyter rank.

### SetViceHost
**Usage:** `setvicehost member_name`
**Example:** `\setvicehost BillyJoe`

Sets member to vice host rank.

### WarReport
**Usage:** `warreport [optional page #]`
**Example:** `\warreport 2`

Displays information and a URL link to attacks and defenses in your alliance war reports of the page specified. Displays page 1 if none is specified.

 . ```
00:11:03  Command: warreport
00:11:04  Page: 1/1018
00:11:04  ATT null Guy Attack City(111,222) on Mon May 23 2011 11:43:53 PM from Town(222,333) Guy to Town(222,222) EnemyGuy
00:11:04  attackers: a:99000/99000, cata:1000/1000
00:11:04  defenders: wo:0/10255, w:0/110422, p:0/19470, sw:0/21261, a:60293/65646, t:0/6231, c:450/450, cata:282/1655, b:3200/3200, cp:0/40
Blah Blah Blah
```

### Who
**Usage:** `who name`
**Example:** `\who Bob`

Looks up statistical information for the specified name.

 . ```
00:15:33  Command: who Bob
00:15:34  Player info: bob, alliance: TuffGuys, castle: 1, pres: 3666417, honor: 0, rank: 123, pos: Captain, title: Knight, pop: 45678
```
