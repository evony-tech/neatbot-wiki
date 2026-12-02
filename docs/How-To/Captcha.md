# Captcha

> **Category:** How-To

## Captcha Pricing & Payments
Captcha solving rates are as follows: 
 
 * $2.20/1000 - Super VIP Group - requires $50+ donation to NeatPortal
 * $2.50/1000 - VIP Group - requires $25+ donation to NeatPortal
 * $3.20/1000 - Community Member - gained by participating & being promoted on NeatPortal forums
 * $7.00/1000 - Registered User - gained by simply registering and activating your acct via email link on NeatPortal forums
 * Unregistered users will not be able to use CAPTCHA auto-solving, due to being unable to adjust profile settings on the forum.

Payments for the actual service with De-Captcher.com must be paid to De-Captcher.com, as detailed below. Donations to our forum will get you a lower cost per CAPTCHA, but you must still pay the solvers for the solving...they are a separate company entirely from NeatPortal.

## Setting up a De-captcher account
```
Go to http://www.de-captcher.com and click Register in the top right. Fill out the account name, email, and password you want. Solve the CAPTCHA (ironic, huh?) and click Register.
```

![](http://i.imgur.com/xm36Y6i.png) *(dead link — no archive.org capture found)*

```
After registering and logging in, click Balance at the top of the page. You can view your current balance and load funds into your account here. To load initial funds, click one of the orange links with the amount you want. De-captcher.com requires a minimum of $10 per payment.
```

![](http://i.imgur.com/C9C7tps.png) *(dead link — no archive.org capture found)*

```
Now go back to the Home link at the top of the page, and note down your Port information. You do not need to worry about the API servers, the bot does that part for you. You may like to remember this location to check the de-captcher.com server load for the future.
```

![](http://i.imgur.com/YZ3HXID.png) *(dead link — no archive.org capture found)*

```
Now you can close the de-captcher.com page.
```

## Setting up your Forum Profile
```
Go to the NeatPortal forum at http://forum.neatportal.com and click User Control Panel -> Overview -> Profile.
```

![](http://i.imgur.com/vzCIX4l.png) *(dead link — no archive.org capture found)*

```
In here you will need to fill out your De-captcher.com username, password, and port. **THE DE-CAPTCHER.COM USERNAME AND PASSWORD ARE CASE SENSITIVE!** The username and password are what you registered with for De-captcher.com. The port is the number you noted from the previous step at the "Home" link. Click Submit at the bottom of the forum profile.
```

![](http://i.imgur.com/xrDkjtG.png) *(dead link — no archive.org capture found)*

## Setting up the Bot
```
Once you click Submit at the bottom of the forum profile, your Forum Secret Key (commonly referred to as 'ssk') will be automatically filled out if it isn't already. Your authorization token as well will be refreshed. Please see the Forum Linking wiki page now to link your bot to the forum if it isn't already. If you've done the "VIP Verification" process to link your bots, then you're already set and can continue below
```

Right click and open this in a new tab so you don't lose your place here! CLICK >>>>> ForumLinking <<<<<

```
After you've linked your bots to the forum and setup your forum profile with your De-Captcha.com info, you need to tell the bots to solve CAPTCHAs for you. In the bot's Advanced Tab in Global Settings, check the box to "Enable CAPTCHA solving". If you wish for all to be auto-solved without giving you a chance to manually do them, fill out "0" for the Auto-Solve delay. If you wish to solve them yourself and save a little money when you're around, input a number other than 0. This number will be how many seconds the CAPTCHA is displayed in the bot for you to solve it. If you fail to solve it within that many seconds, it will auto-solve instead. You can enable CAPTCHA solving for multiple accounts at once via the *command line parameter* -captchaautosolve 1 either in CmdParms file or at the bottom of the Director.
```

![](http://i.imgur.com/DwvzLJw.png) *(dead link — no archive.org capture found)*

```
The bot has an npc farming throttle to help alleviate some of the frequency in CAPTCHAs. This is set up in the same place on the Advanced Tab in Global Settings. What happens is the bot will farm until it receives a CAPTCHA, then it will continue to farm for <x> minutes afterwards and then pause. It will stay paused for <y> minutes before resuming farming. In the screenshot above, it will farm for 4 minutes after it receives the first CAPTCHA, and then pause for 41 minutes.
```

```
Assuming you set everything up correctly on both the Forum profile and the bot's Forum tab, then you should see your De-captcher.com account balance displayed below the farming throttle settings, as shown above. The error messages, if there are any, are usually fairly descriptive, i.e., "Please enter a valid Secret Key" would mean the one you entered is not valid. Double check that you have linked your bot to the forum correctly.
```
