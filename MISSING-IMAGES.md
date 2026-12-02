# Missing Images — Help Wanted

41 image embeds in this wiki point at long-dead image hosts (postimg, imgur,
tinypic, imageshack) with **no capture on archive.org** — we checked every one
([details](https://github.com/evony-tech/neatbot-wiki/commit/2179097)). They
can only come back if someone recreates them.

**How to help:** take a fresh screenshot that shows the same thing (the
surrounding text below tells you what each image illustrated), then open a PR
that

1. adds the file under `assets/` (PNG preferred, descriptive name),
2. replaces the dead link + the *(dead link …)* note on the listed line with
   `![description](relative/path/to/assets/your-file.png)`.

Don't worry about matching the original pixel-for-pixel — a current, readable
screenshot of the same feature is better than a 2013 one. If the feature no
longer exists, a PR that removes the stale image reference (and says so) is
just as valuable.

---

## [RenameCity](docs/Commands/City-Commands/RenameCity.md) — 4 missing

- **line 12**, section *RenameCity* — original: `http://imageshack.us/a/img411/2904/citylogo01.png`
  - context before: “Change a city's name and (optionally) picture. The picture IDs are as follows:”
- **line 13**, section *RenameCity* — original: `http://imageshack.us/a/img802/2310/citylogo02.png`
  - context before: “Change a city's name and (optionally) picture. The picture IDs are as follows:”
- **line 14**, section *RenameCity* — original: `http://imageshack.us/a/img209/3374/citylogo03.png`
- **line 15**, section *RenameCity* — original: `http://imageshack.us/a/img16/9365/citylogo04.png`

## [Screen](docs/Commands/Informational-Commands/Screen.md) — 1 missing

- **line 85**, section *addEvent* — original: `http://s2.postimg.org/fjszrspax/8_MXMAg_J.png`
  - context before: “Example:”
  - context after: “``` **Note**”

## [NEATO](docs/Extras/NEATO.md) — 6 missing

- **line 15**, section *Follow these few steps to get yourself started and launched into the NEATO experiance.* — original: `http://s24.postimg.org/r7lp5mwmt/title658568706.png`
  - context before: “###### Follow these few steps to get yourself started and launched into the NEATO experiance. Step **one**, Download the NEATOSetup.exe file and run it”
  - context after: “Step **two**, in the window that appears click next:”
- **line 19**, section *Follow these few steps to get yourself started and launched into the NEATO experiance.* — original: `http://s24.postimg.org/bsr9g98l1/Selection_069.png`
  - context before: “Step **two**, in the window that appears click next:”
  - context after: “Step **three**, in the window that appears click next:”
- **line 23**, section *Follow these few steps to get yourself started and launched into the NEATO experiance.* — original: `http://s21.postimg.org/l4e8gb687/Selection_070.png`
  - context before: “Step **three**, in the window that appears click next:”
  - context after: “Step **four**, in the window that appears click Install:”
- **line 27**, section *Follow these few steps to get yourself started and launched into the NEATO experiance.* — original: `http://s3.postimg.org/xhcp6jlf7/here.png`
  - context before: “Step **four**, in the window that appears click Install:”
  - context after: “Step **five**, in the window that appears click Finish:”
- **line 31**, section *Follow these few steps to get yourself started and launched into the NEATO experiance.* — original: `http://s18.postimg.org/qf1hlb9kp/Selection_072.png`
  - context before: “Step **five**, in the window that appears click Finish:”
  - context after: “Step **six**, in your favorate browser navigate to http://localhost:82/”
- **line 35**, section *Follow these few steps to get yourself started and launched into the NEATO experiance.* — original: `http://s29.postimg.org/vw04yucxh/Selection_073.png`
  - context before: “Step **six**, in your favorate browser navigate to http://localhost:82/”
  - context after: “**Finally**, Enjoy NEATO!”

## [BuildingFunctions](docs/Functions/BuildingFunctions.md) — 1 missing

- **line 49**, section *getBuildingByPosId* — original: `http://i47.tinypic.com/21c5gro.jpg`
  - context before: “You can find the positions with this:”
  - context after: “### countBuilding **Usage:** `city.countBuilding(BuildingType[,MinLevel[,MaxLevel]])`”

## [incomingResources](docs/Functions/incomingResources.md) — 2 missing

- **line 6**, section *function* — original: `http://guide.neatportal.com/moin_static/applets/FCKeditor/editor/images/spacer.gif`
  - context before: “> **Category:** Functions ### function”
  - context after: “function that returns the amount of resources incoming to a city based on the incoming resources in an object form. (food,wood,stone,iron,gold,total)”
- **line 31**, section *example:* — original: `http://img197.imageshack.us/img197/1314/xvel.png`
  - context before: “echo city.incomingResources().food ```”
  - context after: “would output 240,000,000”

## [AutorunScripts](docs/How-To/AutorunScripts.md) — 2 missing

- **line 10**, section *AutorunScripts* — original: `http://s30.postimg.org/iwkjw7sa9/Selection_064.png`
  - context before: “To use this feature, first check the box for autorun scripts on the login screen and then log in: ```”
  - context after: “``` Secondly, go to the scripts window in each city that you wish to have scripts autorunning in, and add "label autorun" where you want the bot to start (i.e., it is not required to be the first line). The bot will trea”
- **line 15**, section *AutorunScripts* — original: `http://s17.postimg.org/bwrk3mjgf/Selection_065.png`
  - context before: “Secondly, go to the scripts window in each city that you wish to have scripts autorunning in, and add "label autorun" where you want the bot to start (i.e., it is not required to be the first line). The bot will treat th”

## [Captcha](docs/How-To/Captcha.md) — 6 missing

- **line 21**, section *Setting up a De-captcher account* — original: `http://i.imgur.com/xm36Y6i.png`
  - context before: “Go to http://www.de-captcher.com and click Register in the top right. Fill out the account name, email, and password you want. Solve the CAPTCHA (ironic, huh?) and click Register. ```”
  - context after: “``` After registering and logging in, click Balance at the top of the page. You can view your current balance and load funds into your account here. To load initial funds, click one of the orange links with the amount yo”
- **line 27**, section *Setting up a De-captcher account* — original: `http://i.imgur.com/C9C7tps.png`
  - context before: “After registering and logging in, click Balance at the top of the page. You can view your current balance and load funds into your account here. To load initial funds, click one of the orange links with the amount you wa”
  - context after: “``` Now go back to the Home link at the top of the page, and note down your Port information. You do not need to worry about the API servers, the bot does that part for you. You may like to remember this location to chec”
- **line 33**, section *Setting up a De-captcher account* — original: `http://i.imgur.com/YZ3HXID.png`
  - context before: “Now go back to the Home link at the top of the page, and note down your Port information. You do not need to worry about the API servers, the bot does that part for you. You may like to remember this location to check th”
  - context after: “``` Now you can close the de-captcher.com page.”
- **line 44**, section *Setting up your Forum Profile* — original: `http://i.imgur.com/vzCIX4l.png`
  - context before: “Go to the NeatPortal forum at http://forum.neatportal.com and click User Control Panel -> Overview -> Profile. ```”
  - context after: “``` In here you will need to fill out your De-captcher.com username, password, and port. **THE DE-CAPTCHER.COM USERNAME AND PASSWORD ARE CASE SENSITIVE!** The username and password are what you registered with for De-cap”
- **line 50**, section *Setting up your Forum Profile* — original: `http://i.imgur.com/xrDkjtG.png`
  - context before: “In here you will need to fill out your De-captcher.com username, password, and port. **THE DE-CAPTCHER.COM USERNAME AND PASSWORD ARE CASE SENSITIVE!** The username and password are what you registered with for De-captche”
  - context after: “## Setting up the Bot ```”
- **line 63**, section *Setting up the Bot* — original: `http://i.imgur.com/DwvzLJw.png`
  - context before: “After you've linked your bots to the forum and setup your forum profile with your De-Captcha.com info, you need to tell the bots to solve CAPTCHAs for you. In the bot's Advanced Tab in Global Settings, check the box to "”
  - context after: “``` The bot has an npc farming throttle to help alleviate some of the frequency in CAPTCHAs. This is set up in the same place on the Advanced Tab in Global Settings. What happens is the bot will farm until it receives a ”

## [ForumLinking](docs/How-To/ForumLinking.md) — 5 missing

- **line 32**, section *ForumLinking* — original: `http://i.imgur.com/7koP1pA.png`
  - context before: “First, click your user control panel on the top left of the forum ```”
  - context after: “``` Now click to view your Profile. If this is your first time viewing your profile and/or a newly created account on the forum, please scroll to the bottom and hit "Submit". This will ensure the next stuff is saved for ”
- **line 38**, section *ForumLinking* — original: `http://i.imgur.com/j9Mlg1w.png`
  - context before: “Now click to view your Profile. If this is your first time viewing your profile and/or a newly created account on the forum, please scroll to the bottom and hit "Submit". This will ensure the next stuff is saved for you ”
  - context after: “``` Next, copy your shared secret key and enter it at the bottom of the director under "Custom Params" as -ssk <yourkeyhere>.”
- **line 56**, section *ForumLinking* — original: `http://i.imgur.com/lpm3dx7.png`
  - context before: “*Not really important note* If you want to shut up the "Decaptcher username/password/port/network error" errors you can also add -captchaautosolve 0 to the Custom Params box on the Director to disable the bot's captcha s”
  - context after: “``` Now restart all your bots. DO NOT refresh your forum profile page until your bots are finished restarting. If you refresh it will create a new authentication token. If you do refresh and get a new one, replace the on”
- **line 62**, section *ForumLinking* — original: `http://i.imgur.com/5hnO1Oi.png`
  - context before: “Now restart all your bots. DO NOT refresh your forum profile page until your bots are finished restarting. If you refresh it will create a new authentication token. If you do refresh and get a new one, replace the one at”
  - context after: “``` After all your bots have started up, you can safely refresh the profile page. You should see all your bot's userhashes entered in the bottom. These hashes are found in the bot's Global Settings -> About tab, if you'r”
- **line 70**, section *ForumLinking* — original: `http://i.imgur.com/KmzM2AI.png`
  - context before: “After successfully linking your bots to your forum account, delete the -ssk and -token entries at the bottom of the Director in the "Custom Params" box. ```”
  - context after: “``` You only have to setup your bots like this one time. Once you're done setting them up, delete the -ssk and -token entries as stated above (and the -captchaautosolve 0 one if you added it too). Enjoy and thank you for”

## [Linux-Binary](docs/Setup/Linux-Binary.md) — 4 missing

- **line 19**, section *Linux Binary* — original: `http://img21.imageshack.us/img21/9746/l8ij.png`
  - context before: “You will need a program to unzip the archive, and probably already have one installed. After extracting your bot, right-click on it and choose properties.  On the Permissions tab, checkmark the option to *allow executing”
  - context after: “``` Now run your bot. At the login screen, you will need to enter your Evony username (email address) and password, as well as the server you play on. If you play on a regular server, just type the number, for example "1”
- **line 33**, section *Linux Binary* — original: `http://s23.postimg.org/5jvtmuwp7/Screenshot_from_2015_02_15_22_17_50.png`
  - context before: “It has been reported that on a fresh installation of Ubuntu 64-bit system that the bot shows up with a blank white screen. The solution for this is: **sudo apt-get install ia32-libs** ```”
  - context after: “``` Once logged in, right click anywhere in the bot and click "Settings".”
- **line 38**, section *Linux Binary* — original: `http://s10.postimg.org/532cbok8p/Menu_061.png`
  - context before: “Once logged in, right click anywhere in the bot and click "Settings". ```”
  - context after: “``` In the window that pops up, slide the bar to the right to increase the storage size allowed by Flash for the bot. If you set this too small, you will have a problem with goals and scripts not saving. Click Close on t”
- **line 43**, section *Linux Binary* — original: `http://img29.imageshack.us/img29/278/linuxsetup3.png`
  - context before: “In the window that pops up, slide the bar to the right to increase the storage size allowed by Flash for the bot. If you set this too small, you will have a problem with goals and scripts not saving. Click Close on the p”
  - context after: “``` In order to view war reports on the bot, you need the warreport.swf. Unfortunately due to limitations in the software we use to create the binary builds, we can't automatically uncompress this file and the images it ”

## [Mac-Binary](docs/Setup/Mac-Binary.md) — 3 missing

- **line 18**, section *Mac Binary* — original: `http://imageshack.us/a/img20/9448/macsetup1n.jpg`
  - context before: “You can save the zip file anywhere you like. Unpack the archive, the NEAT.app will be what you double click to run the bot. ```”
  - context after: “``` Now run your bot. At the login screen, you will need to enter your Evony username (email address) and password, as well as the server you play on. If you play on a regular server, just type the number, for example "1”
- **line 37**, section *Mac Binary* — original: `http://imageshack.us/a/img29/278/linuxsetup3.png`
  - context before: “In the window that pops up, slide the bar to the right to increase the storage size allowed by Flash for the bot. If you set this too small, you will have a problem with goals and scripts not saving. Click Close on the p”
  - context after: “``` Some people have reported that they are unable to adjust the slider bar on their Mac binary bots. If yours will not let you adjust that way, you can adjust the storage settings at http://www.macromedia.com/support/do”
- **line 42**, section *Mac Binary* — original: `http://img545.imageshack.us/img545/9257/9f0m.png`
  - context before: “Some people have reported that they are unable to adjust the slider bar on their Mac binary bots. If yours will not let you adjust that way, you can adjust the storage settings at http://www.macromedia.com/support/docume”
  - context after: “``` If you plan to run multiple accounts with the bot, you may want to use the MacManager to launch them. You are able to run the bot by itself without a launching program, but you will need to type in the email and pass”

## [MacManager](docs/Setup/MacManager.md) — 6 missing

- **line 14**, section *MacManager* — original: `http://imageshack.us/a/img339/1431/macsetup2.png`
  - context before: “To download the Manager for Mac OSX, go to https://github.com/mquinnv/Java-Binary-Manager. ```”
  - context after: “``` Click on Downloads:”
- **line 19**, section *MacManager* — original: `http://imageshack.us/a/img69/3860/macsetup3.png`
  - context before: “Click on Downloads: ```”
  - context after: “``` Click download as zip and copy the downloaded file to your NeatBot application directory:”
- **line 24**, section *MacManager* — original: `http://imageshack.us/a/img823/8857/macsetup4.jpg`
  - context before: “Click download as zip and copy the downloaded file to your NeatBot application directory: ```”
  - context after: “``` Unpack the archive:”
- **line 29**, section *MacManager* — original: `http://imageshack.us/a/img854/9974/macsetup5.jpg`
  - context before: “Unpack the archive: ```”
  - context after: “``` For convenience, you can copy the .app to the main directory and close all the branches:”
- **line 34**, section *MacManager* — original: `http://imageshack.us/a/img708/5610/macsetup6.jpg`
  - context before: “For convenience, you can copy the .app to the main directory and close all the branches: ```”
  - context after: “``` Each time that you download a new version of the NEAT.app you may want to run it once manually - i.e. double-click on NEAT.app to launch it. This will pause and will bring up the usual message that you are running an”
- **line 41**, section *MacManager* — original: `http://imageshack.us/a/img5/6585/macsetup7.jpg`
  - context before: “Now run the Binary Manager.app. Once opened click the CHANGE button at the bottom, and select the NEAT.app. ```”
  - context after: “``` You may add accounts and groups as shown in the image above. In this example there is a group "Neat Wiki" added, and 3 accounts for it: Wiki 1, Wiki 2, and Wiki 3.”

## [Windows-Binary](docs/Setup/Windows-Binary.md) — 1 missing

- **line 32**, section *Windows Binary* — original: `http://imageshack.us/a/img29/278/linuxsetup3.png`
  - context before: “In the window that pops up, slide the bar to the right to increase the storage size allowed by Flash for the bot. If you set this too small, you will have a problem with goals and scripts not saving. Click Close on the p”
  - context after: “``` If you plan to run multiple accounts with the bot, it is suggested you use the *Director* or the Manager to launch them. You are able to run the bot by itself without these launching programs, but you will need to ty”
