# Trotta Mail over MCP

Server: `https://api.trotta.email/mcp` (Streamable HTTP, OAuth sign-in or `Authorization: Bearer <key>`).

## Claude Code
    claude mcp add --transport http trotta https://api.trotta.email/mcp
    claude mcp login trotta

## Cursor (`~/.cursor/mcp.json`)
    { "mcpServers": { "trotta": { "url": "https://api.trotta.email/mcp" } } }

## Codex
    codex mcp add trotta --url https://api.trotta.email/mcp
    codex mcp login trotta

More setups: https://trotta.email/integrations
