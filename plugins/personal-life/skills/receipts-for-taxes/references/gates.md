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
- **Moves:** `mv` on `ask` means the person approves every move, including routine ones inside
  the folder. That's the point of the first two weeks. After that, they can move `mv` to
  `allow` and keep hand-offs as an instruction, or keep approving.
- **`scripts/drain.sh`:** running it is one approval. The moves inside it aren't asked about
  separately, which is why it only ever moves files from drop folders into `processing/`.

Check the current Claude Code documentation for the exact permission syntax before relying on
it, and show the person the final file.

## In the Claude desktop app

Use the skill with the tax-year folder connected, so the ledgers last between
conversations. The app asks before using connected tools that act on outside services. Tell the person to keep
those approvals on for accounting, banking and email connectors, and never to switch them to
"always allow" for anything that writes.

## What stays an instruction

Say plainly which rules have no setting behind them on the person's surface (for example,
"don't put medical details in summaries"). Those depend on the person checking the first few
weeks of output.
