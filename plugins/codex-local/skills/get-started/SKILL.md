---
name: get-started
description: Set up Stacksona Memory Mesh, verify the connection, and guide the user through their first saved memory and recall.
---
# Get started with Memory Mesh

1. Call `manage_room` with `action: bootstrap` to discover the personal workspace. If authorization is missing, direct the user to connect and approve OAuth in their host; do not ask for a token. Stop if access fails.
2. Confirm the personal scope, then ask the user for one non-sensitive preference they want remembered (for example, a reporting format). Ask before saving; no capture merely because this skill ran.
3. Follow the bundled memory-mesh skill: choose a stable key, get it first, create only when absent, compare unchanged matches, and use revision and permission checks for changes. Use a fresh UUID operation ID for the logical write. Never store secrets or transcripts.
4. Retrieve the exact key with `recall_memory` and report success only if the service returned the record. Explain how to open a **new session** and request that same key, and optionally connect another host using the same account.
5. Link to https://memory.stacksona.com/app to manage connected agents and memory. Capture stays off unless the user opts in separately.

Keep setup short. Never claim a connection, write, retrieval, or later-session check happened without the corresponding actual tool result.
