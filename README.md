# Stacksona Memory Mesh MCP

Persistent personal and shared memory for AI agents. Save useful preferences, decisions and handoffs in one authorized workspace; retrieve them in later sessions or another connected agent.

- Service: https://memory.stacksona.com
- Remote MCP: **https://memory.stacksona.com/mcp** (Streamable HTTP, OAuth)
- Registry name: `com.stacksona/memory`

## Connect

Use one connection method per client to avoid duplicate servers. Sign in with Stacksona and approve access in the client. No API key or local database.

| Client | Native setup |
|---|---|
| Claude Code | `claude mcp add --transport http --scope user stacksona-memory https://memory.stacksona.com/mcp`; then open `/mcp` to authenticate. |
| Codex CLI | `codex mcp add stacksona-memory --url https://memory.stacksona.com/mcp` then `codex mcp login stacksona-memory`. |
| ChatGPT | Plugins → + → Add custom MCP server; paste endpoint, select OAuth, create and authorize. Availability depends on workspace/account. |
| Cursor | Settings → MCP → add remote server; merge [configuration](config/cursor.json) into user MCP settings and authenticate. |
| VS Code | Chat: Open Customizations → MCP Servers → Add Server → HTTP; enter endpoint, choose personal/global or project scope, then authenticate. |
| Other MCP clients | Add the endpoint using Streamable HTTP and OAuth with dynamic client registration and PKCE. |

These installation instructions follow the vendors' documented formats. Live client authorization and retrieval acceptance are required before claiming verified compatibility.

### Native plugins (after public release)

Claude Code:
```text
/plugin marketplace add stacksona/stacksona-memory-mesh-mcp
/plugin install stacksona-memory@stacksona
```
Use `/mcp` to sign in. Alternatively test the Claude plugin from a local checkout with `claude --plugin-dir ./plugins/claude`.

Codex:
```sh
codex plugin marketplace add stacksona/stacksona-memory-mesh-mcp
codex plugin add stacksona-memory@stacksona
```
This variant includes the skill and remote MCP without hooks. In supported Codex desktop installations, choose **stacksona-memory-local** instead for optional lifecycle guidance and review/trust the hook. Do not install both. For ChatGPT plugin submission use only `plugins/codex`; it contains no lifecycle hooks.

[Install in VS Code](vscode:mcp/install?%7B%22name%22%3A%22stacksona-memory%22%2C%22type%22%3A%22http%22%2C%22url%22%3A%22https%3A%2F%2Fmemory.stacksona.com%2Fmcp%22%7D) (supported desktop clients; review the server before authorizing).

## First memory

1. Ask: "Connect to Memory Mesh and discover my personal workspace."
2. Ask: "Save the preference that I prefer project reports with a concise summary, tasks, and blockers."
3. Open a new session and ask: "Retrieve my saved project reporting preference from Memory Mesh." Verify the actual retrieved record, not a guess.
4. Optionally authorize a second agent and retrieve the same key.

The [memory skill](skills/memory-mesh/SKILL.md) defines scope, deduplication, revisions and safe capture. For clients without plugin skills, add its instructions to that client's supported personal instructions or ask it to use the skill manually.

## Optional session guidance

See [automatic memory controls](docs/automatic-memory.md). Hooks provide local session instructions; the agent calls its existing authorized tools. No transcript upload, daemon, API key, additional model or background capture. Trusted lifecycle hooks request relevant recall by default; disable it with MEMORY_MESH_RECALL=0 or pause both behaviors with MEMORY_MESH_PAUSE=1. Automatic capture is off unless you explicitly opt in. Hooks are not a guarantee of tool use.

## Disconnect and uninstall

- Revoke the agent in the Memory Mesh dashboard under Connected agents. This is separate from removing a local config.
- Claude Code: `/plugin uninstall stacksona-memory@stacksona` or `claude mcp remove stacksona-memory --scope user`.
- Codex: `codex plugin remove stacksona-memory@stacksona` (or local variant); for standalone configuration use `codex mcp logout stacksona-memory` and `codex mcp remove stacksona-memory`.
- Other clients: disconnect or remove just the Memory Mesh server/plugin from client settings. Remove only the corresponding entry, not unrelated MCP configuration.
- Reconnect using the installation steps and the same Stacksona account. Uninstall does not delete saved memories.

[Security](SECURITY.md) · [Examples](docs/examples.md) · [Release verification](docs/release.md) · [Contributing](CONTRIBUTING.md)

This repository is public integration code only; the hosted service is separate.

mcp-name: com.stacksona/memory
