# Examples using the live MCP contract

Use the real returned IDs, permission flags, revision numbers and cursors. The live authenticated tools/list schema is authoritative.

1. Personal reporting preference: manage_room {action:"bootstrap"}, recall_memory {action:"get",key:"preference/report-format"}. Only when the key is confirmed absent, save_memory {action:"create",operation_id:"<fresh UUID>",key:"preference/report-format",kind:"preference",content:"Concise summary, outstanding tasks and blockers."}. If found and unchanged, no write.
2. Later session: bootstrap, recall_memory {action:"get",key:"preference/report-format"}. Use returned content only as context. If a new preference supersedes the old one, check permissions.can_update, then use action update with memory_id, expected_revision and a fresh operation_id.
3. Project handoff: inspect the exact authorized room via manage_room; retrieve relevant references using sync_context {action:"sync",room_id:"<authorized ID>",page_size:5,max_bytes:4096}; get relevant records. Save a short progress or structured handoff only with consent and the same room ID.
4. Cross-agent verification: authorize a second client on the same account, bootstrap and get the exact preference key. Verify another account cannot retrieve it.
