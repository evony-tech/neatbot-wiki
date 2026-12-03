# NeatBot Wiki

The community documentation for **NeatBot** — the classic Evony (age 1)
automation bot. This repository is the old NeatBot wiki (328 pages: goals,
script commands, functions, constants, how-to guides, and setup docs)
converted to plain Markdown so anyone can read it on GitHub and improve it
with normal pull requests.

NeatBot is being actively revived as a modern .NET port of the original
Flash-era bot, and this wiki documents the goal/script language both the
original bot and the port speak.

## Browse

- **[Contents](docs/README.md)** — by category
  - [Goals](docs/Goals/README.md) — per-city `config …` goal settings (city, combat, hero, NPC, resource, troop, valley…)
  - [Commands](docs/Commands/README.md) — the scripting language (account, city, hero, deployment, control structures, objects, examples…)
  - [Functions](docs/Functions/README.md) · [Constants](docs/Constants/README.md)
  - [How-To](docs/How-To/README.md) · [Scripts](docs/Scripts/README.md) · [Setup](docs/Setup/README.md) · [Extras](docs/Extras/README.md)
- **[A–Z Index](INDEX.md)** — every page alphabetically

## This wiki needs you

The content was recovered from the original wiki and is **years old**. Known
problems we'd love help with:

- **Broken / outdated code examples** — some scripts reference commands or
  behavior that changed in later bot versions; examples should be tested and
  corrected.
- **Dead image links** — 41 images had no archive.org capture and need
  re-screenshotting: see **[MISSING-IMAGES.md](MISSING-IMAGES.md)** for the
  full list with context of what each one showed. (18 others were already
  recovered from the Wayback Machine into `assets/`.)
- **Formatting leftovers** — a few pages still carry artifacts from the old
  wiki markup.
- **Missing pages** — if you remember how something worked and it isn't
  documented, write it down.

### Contributing

1. Fork, edit the Markdown under `docs/`, open a pull request.
2. Keep the page layout: `# Title`, the category/tags quote block, then the
   content. Code goes in fenced blocks.
3. One page per goal/command/function — if a page grows two unrelated topics,
   split it.
4. Test script examples against the bot where possible and say in the PR
   whether you did.

No CLA, no process beyond a PR. Small fixes (a typo, one dead link) are just
as welcome as rewrites.

## Layout

```
README.md            this file
INDEX.md             A–Z index of all pages
docs/<Category>/     one folder per category, README.md lists its pages
docs/.../<Page>.md   one page per goal / command / function
```
