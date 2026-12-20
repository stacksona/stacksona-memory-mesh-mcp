# Release checklist

- Validate server.json with the official MCP Registry publisher. Confirm namespace ownership; publish via DNS authentication for stacksona.com using an authorized publisher credential outside source control.
- Confirm production OAuth metadata, unauthenticated challenge, DCR, PKCE, refresh, tools/list and scoped calls. Do not use real customer data.
- Claim Glama ownership with glama.json and complete remote endpoint health testing with an authorized test account.
- Test fresh installs and removal in actual Claude Code, Codex, ChatGPT, Cursor and VS Code. Verify a second session and second authorized client can retrieve a saved test record. Test rejection across accounts, stale revisions, pause/exclusions and quotas.
- Submit hook-free plugins/codex to OpenAI's public plugin directory; hook-enabled plugins/codex-local is manual desktop only. Follow current Claude Code marketplace submission rules. No marketplace approval or registry publication is implied.
- Before releasing update the version and verify public repository visibility, manifests, docs and links.

Official references: https://modelcontextprotocol.io/registry/about · https://code.claude.com/docs/en/plugins-reference · https://code.claude.com/docs/en/hooks · https://developers.openai.com/plugins/build/plugins · https://learn.chatgpt.com/docs/hooks · https://cursor.com/docs/mcp · https://code.visualstudio.com/docs/agent-customization/mcp-servers
