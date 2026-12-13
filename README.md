# CC4NC Skills

Free Claude skills for your personal life and your work as an executive, from
[Claude Code for Non-Coders](https://claudecodefornoncoders.substack.com) by Daniel Williams.

Each skill comes from something I actually run in my own life. It files, sorts and drafts. It
never gives tax, legal or medical advice, and it never touches money or outside services without
your approval. The newsletter covers the why and how behind each one: what I decided, what broke,
and how to fit it to your own life.

## Skills

| Skill | Portfolio | Version | What it does |
|---|---|---|---|
| [receipts-for-taxes](plugins/personal-life/skills/receipts-for-taxes/SKILL.md) | Personal life | 1.1.0 | Turns a year of receipts and bank statements into clean ledgers for your accountant, shaped to your life (a rental, a side business and more) |

More are coming in both portfolios: personal life, and executive.

## Install

**Easiest:** use the skills library page and its Share with Claude button. It gives you a prompt
that has Claude show you the skill, explain what it will never do, and install it only after you
say yes.

**Claude desktop app:** download the skill's zip from the library page or from this repo's
[releases](https://github.com/danieleugenewilliams/cc4nc-skills/releases), upload it as a skill
in Claude's settings, then use it in Cowork with your tax-year folder connected. A plain chat
can't keep the folder between conversations.

**Claude Code:**

```
/plugin marketplace add danieleugenewilliams/cc4nc-skills#v1.1.0
/plugin install personal-life@cc4nc-skills
```

The one-line install doesn't show you the files first, so read them at the tag before you run
it. Each release's notes and the library page give the commands for that version.

Always link to a tagged version (for example `v1.1.0`) rather than the main branch, so the
skill you reviewed is the skill you install.

## Before you install anything

Read the skill first. Every skill here starts with a plain list of what it will never do. If a
skill from anywhere, including this repo, asks Claude to skip showing you what it's about to do,
don't install it.

## Releasing a skill

Every release ships with its zip and its release notes:

1. Bump the version in the skill's `CHANGELOG.md`, `plugin.json` and `marketplace.json`.
2. Run `python3 tools/release.py <skill-name>`. It checks that the three versions agree, builds
   `dist/<skill>-v<version>.zip` and writes `releases/<skill>-v<version>.md`.
3. Read the notes, edit them if needed, then run it again with `--publish` to commit, tag,
   push and create the GitHub release with the zip attached.

## License

MIT. See [LICENSE](LICENSE). Use, adapt and share these skills freely.
