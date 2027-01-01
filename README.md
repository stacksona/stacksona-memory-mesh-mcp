# Stacksona Memory Mesh MCP

Memory Mesh provides persistent, shared memory for AI agents across sessions and MCP clients. Store preferences, project decisions and handoffs in personal or shared workspaces.

[Connect an agent](https://memory.stacksona.com/connect) · [Open dashboard](https://memory.stacksona.com/app) · [Pricing](https://memory.stacksona.com/pricing)

Free to get started. No API key, local database, daemon or separate model required.

- **Personal memory:** save and recall durable context with your Stacksona account.
- **Shared project memory:** restore decisions and handoffs across authorized agents.
- **Controlled access:** OAuth, workspace permissions, revision history and agent revocation.

**Remote MCP:** `https://memory.stacksona.com/mcp` · Streamable HTTP · OAuth

## Install in your AI client

Sign in with Stacksona and authorize one connection per client.

| Client | Native setup |
|---|---|
| Claude Code | `claude mcp add --transport http --scope user stacksona-memory https://memory.stacksona.com/mcp`; then open `/mcp` to authenticate. |
| Codex CLI | `codex mcp add stacksona-memory --url https://memory.stacksona.com/mcp` then `codex mcp login stacksona-memory`. |
| ChatGPT | Plugins → + → Add custom MCP server; paste endpoint, select OAuth, create and authorize. Availability depends on workspace/account. |
| Cursor | [Add to Cursor](https://cursor.com/install-mcp?name=stacksona-memory&config=eyJ1cmwiOiJodHRwczovL21lbW9yeS5zdGFja3NvbmEuY29tL21jcCJ9) or merge [configuration](config/cursor.json) into user MCP settings, then authorize. |
| VS Code | Chat: Open Customizations → MCP Servers → Add Server → HTTP; enter endpoint, choose personal/global or project scope, then authenticate. |
| Other MCP clients | Add the endpoint using Streamable HTTP and OAuth with dynamic client registration and PKCE. |

### Choose the right sign-in path

- **Desktop app or local CLI:** start sign-in from the app and complete consent in a browser on that computer. Leave the app open. A temporary loopback callback belongs to the local client.
- **Remote CLI, SSH or development container:** your laptop’s localhost points at your laptop, not the remote process. On Codex versions that list `--no-browser` in `codex mcp login --help`, run `codex mcp login stacksona-memory --no-browser`. Complete consent and enter the returned callback URL **only into the original, trusted CLI**. If you use a custom callback instead, configure a client-owned HTTPS callback that routes to that session and matches the registered redirect. See the [Codex configuration reference](https://developers.openai.com/codex/config-reference/).
- **Hosted app or agent:** use its remote MCP connection screen with the Mesh endpoint and OAuth. Let it supply its registered public HTTPS callback. Do not replace it with localhost, a private IP or a third-party redirect service. If the host cannot complete that flow, choose another supported client above.

An open consent page is not proof of connection. Return to the app, confirm it lists the Mesh tools, then try a save and retrieval. Keep tokens, codes and callback URLs out of chat, support requests and memory records.

### Native plugins (recommended for recurring use)

Claude Code (recent versions):
```text
/plugin install stacksona-memory --marketplace stacksona/stacksona-memory-mesh-mcp
```
For older versions, use the two-step marketplace add and install commands:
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
This variant includes guided setup, the memory skill and remote MCP without hooks. In supported Codex desktop installations, choose **stacksona-memory-local** instead for optional lifecycle guidance and review/trust the hook. Do not install both.

[Install in VS Code](vscode:mcp/install?%7B%22name%22%3A%22stacksona-memory%22%2C%22type%22%3A%22http%22%2C%22url%22%3A%22https%3A%2F%2Fmemory.stacksona.com%2Fmcp%22%7D) (supported desktop clients; review the server before authorizing).

## Save and recall your first memory

After installation, ask your agent to run the bundled `get-started` skill where supported, or use these prompts.

1. Ask: "Connect to Memory Mesh and discover my personal workspace."
2. Ask: "In Memory Mesh, save this preference in my personal workspace under preferences/project-updates: I like project updates to start with the next action."
3. In a fresh chat, ask: "Use Memory Mesh to look up preferences/project-updates, open the saved record, and tell me the preference."
4. Connect a second AI app with the same account. Ask it to open that same record by key. If you saved a different first record, use that key instead.

Check your [dashboard](https://memory.stacksona.com/app) or [setup guide](https://memory.stacksona.com/connect) for server-verified progress. Opening the guide or writing something by hand in the dashboard is not an agent save. A fresh chat may reuse an existing grant; it is not proof that a second agent retrieved your record.

The [memory skill](skills/memory-mesh/SKILL.md) defines scope, deduplication, revisions and safe capture. For clients without plugin skills, add its instructions to that client's supported personal instructions or ask it to use the skill manually.

## Examples

| Use case | Example prompt |
|---|---|
| Personalization | Remember that I prefer concise project reports with tasks and blockers. |
| Project continuity | Recall the decisions we made about the release before we start. |
| Cross-agent handoff | Save a short handoff with completed work, blockers and next steps. |
| Restore context | Retrieve the handoff my other authorized agent saved for this project. |

## Optional session guidance

See [automatic memory controls](docs/automatic-memory.md). Hooks provide local session instructions; the agent calls its existing authorized tools. Trusted lifecycle hooks request relevant recall by default; disable it with MEMORY_MESH_RECALL=0 or pause both behaviors with MEMORY_MESH_PAUSE=1. Automatic capture is off unless you explicitly opt in.

## Troubleshooting

- **Authorization required:** open the client’s MCP connection settings, complete Stacksona sign-in, and allow access. Never paste an OAuth token into chat.
- **Memory not found:** confirm that the agent is connected to the same Stacksona account and personal or selected project workspace. Ask it to retrieve the exact saved key.
- **Duplicate server:** keep only one Memory Mesh connection method in each client. Removing a local configuration does not revoke its account access.
- **Usage limit or permissions:** check [your account](https://memory.stacksona.com/app). 

## Disconnect and uninstall

- Revoke the agent in the Memory Mesh dashboard under Connected agents. This is separate from removing a local config.
- Claude Code: `/plugin uninstall stacksona-memory@stacksona` or `claude mcp remove stacksona-memory --scope user`.
- Codex: `codex plugin remove stacksona-memory@stacksona` (or local variant); for standalone configuration use `codex mcp logout stacksona-memory` and `codex mcp remove stacksona-memory`.
- Other clients: disconnect or remove just the Memory Mesh server/plugin from client settings.
- Reconnect using the installation steps and the same Stacksona account. Uninstall does not delete saved memories.

[Security](SECURITY.md) · [Examples](docs/examples.md) · [Contributing](CONTRIBUTING.md)

The MIT license covers integration code and documentation only. The hosted service is separate; Stacksona names and logo remain Stacksona trademarks.

mcp-name: com.stacksona/memory
