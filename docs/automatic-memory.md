# Automatic memory controls

The optional Claude Code and manually installed Codex desktop plugin hooks emit a small session policy on SessionStart, including resume and compaction when supported. The hook does not call the network, read transcripts, create files, obtain tokens or invoke a model. It uses Python 3 and exits quickly. Native hook approval remains in effect. Other hosts use the skill on demand, not guaranteed automation.

Set these environment variables in the shell launching your client; restart that client after changes. For a desktop client without a configurable launch environment, use explicit session instructions instead.

| Variable | Default | Effect |
|---|---|---|
| MEMORY_MESH_RECALL | 1 (hook-enabled plugins only) | Relevant recall once at session/task initialization. Set to 0 for manual recall only. |
| MEMORY_MESH_CAPTURE | unset | Set to 1 only after understanding that an agent may preserve selected non-sensitive durable facts in your Stacksona account. |
| MEMORY_MESH_SCOPE | personal | personal or project (project requires an explicitly selected authorized workspace). |
| MEMORY_MESH_PAUSE | unset | 1 disables hook guidance immediately on the next hook. Tell the agent to pause in a running session as well. |
| MEMORY_MESH_EXCLUDE | unset | Path-separated absolute excluded project directories (colon on Unix, semicolon on Windows). Applies to their descendants too. |

For example, on Unix:
```sh
export MEMORY_MESH_RECALL=1
export MEMORY_MESH_CAPTURE=0
export MEMORY_MESH_SCOPE=personal
export MEMORY_MESH_EXCLUDE="$HOME/private-project"
```

Installing and trusting a hook-enabled plugin enables relevant recall by default; the existing authorized agent performs the read. Capture is opt-in, never a requirement. A model may choose to save a compact user preference or decision after checking records for duplicates and permission. Ask before saving uncertain or sensitive material. Do not save raw prompts, raw source, conversation histories, credentials or payment information. Capture is model-mediated, not a deterministic data-loss-prevention filter. For strict environments disable capture or disconnect. A handoff can be captured before ending a session by request; a hook after the session exits cannot reliably obtain an authorized, reviewed summary and does not attempt it.

No lifecycle hook is included in the public OpenAI submission package. Native command hooks require trusted local runtime and Python; they are not installed by web-only ChatGPT. Client capabilities and permissions vary.
