# Phase B Validation Report

## Mac Studio → Windy A2A Connectivity

| Check | Status | Details |
|-------|--------|---------|
| A2A HTTP Endpoint | ✅ PASS | `http://100.67.195.58:9902` responded to JSON-RPC SendMessage |
| Windy Hostname | ✅ PASS | `Maingear-Vybe` |
| Windy Uptime | ✅ PASS | `up 1 day, 4 hours, 43 minutes` |
| WSL Path Mapping | ✅ PASS | `/mnt/e/` confirmed → E:\ drive listing includes FlyFission, FlyFission-ops, Hermes directories |
| Python Version (Windy) | ✅ PASS | Python 3.14.9 |
| A2A Protocol | ✅ PASS | JSON-RPC 2.0, v1.0 binding, streaming + push notifications |
| Auth | ✅ PASS | Bearer token accepted, no 401/403 |

## Tool Call Approach

| Method | Status |
|--------|--------|
| `hermes a2a_call` CLI | ❌ FAIL — `a2a_call` not a recognized hermes subcommand |
| Deferred `tool_call` via `tool_call` tool | ❌ FAIL — `calls[0] requires a 'name'` error despite correct schema |
| Direct curl JSON-RPC POST | ✅ PASS — reliable via standard library urllib |

## control-rod-sandbox Isolated Task Test

- Branch: `phase-b-mac-verify-1795994968`
- Commit: pending (before pushing)
- Working tree: clean

## Notes

- The `a2a_call` deferred tool exists in the Hermes codebase at `plugins/platforms/a2a/tools.py` but the `tool_call` transport layer appears broken for it. Workaround: direct HTTP POST with JSON-RPC SendMessage format.
- Windy's agent loop is operational but has variable latency — simple echo (1 word) returns instantly; multi-paragraph task may take 30-60s.
