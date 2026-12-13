# Gates: rules Claude can't talk its way past

An instruction in `CLAUDE.md` can be missed, misread or argued with by something written inside
an email. A setting can't. Turn each approval rule the person gave you in Setup into a setting
where the surface they use allows it, and tell them which rules are still only instructions.

## In Claude Code

Permissions live in `.claude/settings.json` inside the tax-year folder. A starting point, to
adapt with the person:

```json
{
  "permissions": {
    "deny": [
      "Bash(rm:*)",
      "Bash(cp:*)"
    ],
    "ask": [
      "Bash(mv:*)",
      "WebFetch"
    ]
  }
}
```

- **Accounting software or a bank connected through a connector (MCP):** deny every tool that
  creates, edits or deletes, and allow only the read tools. Look up the exact tool names in
  that connector's list and add them to `deny`.
- **Email:** connect it read-only. If the connector offers send, label, archive or delete
  tools, deny them.
- **Moves out of the folder:** keep `mv` on `ask` until the person has watched the hand-offs
  work for two weeks.

Check the current Claude Code documentation for the exact permission syntax before relying on
it, and show the person the final file.

## In the Claude app

The app asks before using connected tools that act on outside services. Tell the person to keep
those approvals on for accounting, banking and email connectors, and never to switch them to
"always allow" for anything that writes.

## What stays an instruction

Say plainly which rules have no setting behind them on the person's surface (for example,
"don't put medical details in summaries"). Those depend on the person checking the first few
weeks of output.
