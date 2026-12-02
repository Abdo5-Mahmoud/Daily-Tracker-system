# Blue Agent System (`blue-agent/`)

Centralized home for all AI mentor skills, `superpowers`, MCP servers, plugins, model registries, and workspace orchestration scripts.

---

## Directory Map

```text
blue-agent/
├── README.md                          # This guide
├── config/
│   ├── MODELS_REGISTRY.md             # Hybrid v2.1 free compute routing docs
│   └── models-registry.json           # Machine-readable routing matrix
├── skills/                            # Custom domain skills (discovered via .agents/skills.json)
│   ├── abdo-personal-mentor/          # v2.0 mentorship & 3-tier attribution protocol
│   ├── amazon-ecommerce-growth/       # v2.0 Flora_Home Amazon Egypt FBA engine
│   ├── autonomous-task-orchestrator/  # v2.0 lifecycle, timeouts & Task Debt orchestration
│   └── visual-asset-generation/       # v2.0 subagent briefs, prompt matrices & compliance
├── plugins/
│   └── notion/                        # Official @notionhq/notion-mcp-server wrapper (.env-backed)
├── superpowers/                       # obra/superpowers v7.0.2 (NTFS junction target)
├── mcp/
│   └── workspace-tools/               # Local Python MCP server (12 tools: market, FBA, mastery, task debt) + tests
└── scripts/                           # Verification gate, git hooks, multi-model router, formatting audit, DAG & lifecycle
```

---

## Verification

```powershell
powershell -ExecutionPolicy Bypass -File blue-agent/scripts/verify_workspace.ps1
powershell -ExecutionPolicy Bypass -File blue-agent/scripts/install_hooks.ps1
python blue-agent/scripts/multi_model_router.py --status
node blue-agent/scripts/audit_text_formatting.js --staged
```
