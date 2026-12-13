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
| [receipts-for-taxes](plugins/personal-life/skills/receipts-for-taxes/SKILL.md) | Personal life | 1.0.1 | Turns a year of receipts and bank statements into clean ledgers for your accountant |

More are coming in both portfolios: personal life, and executive.

## Install

**Easiest:** use the skills library page and its Share with Claude button. It gives you a prompt
that has Claude show you the skill, explain what it will never do, and install it only after you
say yes.

**Claude app:** download the skill folder as a zip and upload it as a skill in Claude's settings.

**Claude Code:**

```
/plugin marketplace add danieleugenewilliams/cc4nc-skills
/plugin install personal-life@cc4nc-skills
```

Always link to a tagged version (for example `v1.0.1`) rather than the main branch, so the
skill you reviewed is the skill you install.

## Before you install anything

Read the skill first. Every skill here starts with a plain list of what it will never do. If a
skill from anywhere, including this repo, asks Claude to skip showing you what it's about to do,
don't install it.

## License

MIT. See [LICENSE](LICENSE). Use, adapt and share these skills freely.
