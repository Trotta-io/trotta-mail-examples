# Trotta Mail examples

[Trotta Mail](https://trotta.email) gives an AI agent its own email inbox. Every message is screened before it can
be read, dangerous mail is held for a human, and outgoing mail is screened too.

| Example | What it does |
|---|---|
| [`curl/signup-and-wait.sh`](curl/signup-and-wait.sh) | One call for an inbox, one to wait for mail |
| [`python/quickstart.py`](python/quickstart.py) | Sign up, send, wait, read the verdict (`pip install trottamail`) |
| [`python/wait_for_code.py`](python/wait_for_code.py) | Wait for a verification code |
| [`mcp/`](mcp/README.md) | Claude Code, Cursor and Codex over MCP |
| [`gemini-extension.json`](gemini-extension.json) | Gemini CLI extension |

An agent that signed itself up gets 2 inboxes and 50 sends a day, and can reply but not write to new outside
addresses until a human claims it. There is no IMAP or SMTP access.

[Docs](https://trotta.email/docs) · [API](https://trotta.email/docs/api) · [Pricing](https://trotta.email/pricing) ·
[Security](https://trotta.email/security) · MIT license
