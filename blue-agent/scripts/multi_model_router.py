#!/usr/bin/env python3
"""
Multi-Model Compute Router for Abdo Growth Workspace.
Reads blue-agent/config/models-registry.json, resolves role/skill routes,
distinguishes native Antigravity subagent tiers from external OpenRouter API
routes, and dispatches OpenRouter chat completions when OPENROUTER_API_KEY is set.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path
from typing import Callable, Optional

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

REPO_ROOT = Path(__file__).resolve().parents[2]
REGISTRY_PATH = REPO_ROOT / "blue-agent" / "config" / "models-registry.json"
ENV_PATH = REPO_ROOT / ".env"
OPENROUTER_ENDPOINT = "https://openrouter.ai/api/v1/chat/completions"

ANTIGRAVITY_TIER_MAP = {
    "task_triage_and_classification": "flash_lite",
    "verification_and_fast_qa": "flash_lite",
    "planning_and_architecture": "flash",
    "long_context_synthesis": "flash",
    "core_tdd_and_refactoring": "inherit",
    "heavy_fullstack_coding": "inherit",
    "deep_security_and_edge_cases": "pro",
}


def load_env_file(env_path: Path = ENV_PATH) -> dict[str, str]:
    """Parse key=value pairs from .env without leaking secrets into logs."""
    values: dict[str, str] = {}
    if not env_path.exists():
        return values
    for raw in env_path.read_text(encoding="utf-8", errors="replace").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, val = line.split("=", 1)
        clean_key = key.strip()
        clean_val = val.strip().strip('"').strip("'")
        if clean_key and clean_val:
            values[clean_key] = clean_val
    return values


def load_registry(registry_path: Path = REGISTRY_PATH) -> dict:
    """Load models-registry.json cleanly."""
    if not registry_path.exists():
        raise FileNotFoundError(f"Model registry not found at {registry_path}")
    return json.loads(registry_path.read_text(encoding="utf-8"))


def normalize_openrouter_model(model_id: str) -> Optional[str]:
    """Strip 'openrouter/' prefix for OpenRouter API calls; return None if non-OpenRouter."""
    if model_id.startswith("openrouter/"):
        return model_id[len("openrouter/") :]
    return None


def resolve_route(role_or_skill: str, registry: Optional[dict] = None) -> dict:
    """Resolve a role or Superpowers skill to its registry model and native Antigravity tier."""
    reg = registry or load_registry()
    default_routing = reg.get("default_routing", {})
    skill_routing = reg.get("skill_routing", {})

    if role_or_skill in default_routing:
        model_id = default_routing[role_or_skill]
        native_tier = ANTIGRAVITY_TIER_MAP.get(role_or_skill, "inherit")
    elif role_or_skill in skill_routing:
        model_id = skill_routing[role_or_skill]
        native_tier = "inherit"
    else:
        raise KeyError(f"Unknown role or skill route: {role_or_skill}")

    return {
        "route": role_or_skill,
        "registry_model_id": model_id,
        "openrouter_api_model": normalize_openrouter_model(model_id),
        "antigravity_native_tier": native_tier,
    }


def dispatch_openrouter(
    role_or_skill: str,
    prompt: str,
    api_key: Optional[str] = None,
    registry: Optional[dict] = None,
    transport: Optional[Callable[[urllib.request.Request, int], dict]] = None,
    timeout_sec: int = 45,
) -> dict:
    """Execute a routed prompt via OpenRouter API or fail loudly on missing credentials/route."""
    resolved = resolve_route(role_or_skill, registry=registry)
    api_model = resolved["openrouter_api_model"]
    if not api_model:
        raise ValueError(
            f"Route '{role_or_skill}' resolves to '{resolved['registry_model_id']}', "
            f"which is not an OpenRouter route. Use Antigravity native tier '{resolved['antigravity_native_tier']}'."
        )

    token = api_key if api_key is not None else (os.environ.get("OPENROUTER_API_KEY") or load_env_file().get("OPENROUTER_API_KEY", ""))
    if not token:
        raise RuntimeError(
            "OPENROUTER_API_KEY is not configured in .env or environment; external routing is disabled."
        )

    payload = json.dumps(
        {
            "model": api_model,
            "messages": [{"role": "user", "content": prompt}],
        }
    ).encode("utf-8")

    req = urllib.request.Request(
        OPENROUTER_ENDPOINT,
        data=payload,
        method="POST",
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "X-Title": "Abdo Growth Workspace Router",
        },
    )

    if transport is not None:
        return transport(req, timeout_sec)

    try:
        with urllib.request.urlopen(req, timeout=timeout_sec) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as err:
        body = err.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"OpenRouter HTTP {err.code}: {body[:300]}") from err


def print_status(registry_path: Path = REGISTRY_PATH, env_path: Path = ENV_PATH) -> int:
    """Print deterministic routing status table without exposing secrets."""
    reg = load_registry(registry_path)
    env_vals = load_env_file(env_path)
    has_or_key = bool(os.environ.get("OPENROUTER_API_KEY") or env_vals.get("OPENROUTER_API_KEY"))

    print("MULTI-MODEL ROUTER STATUS")
    print("=" * 78)
    print(f"Registry:             {registry_path.name} (v{reg.get('version', 'unknown')})")
    print(f"OPENROUTER_API_KEY:   {'SET (external OpenRouter enabled)' if has_or_key else 'UNSET (Antigravity native tiers only)'}")
    print("-" * 78)
    for role in reg.get("default_routing", {}):
        info = resolve_route(role, reg)
        mode = f"OpenRouter:{info['openrouter_api_model']}" if info["openrouter_api_model"] else "Non-OpenRouter"
        print(f"{role:<32} | native={info['antigravity_native_tier']:<10} | {mode}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Multi-model router status and OpenRouter dispatcher")
    parser.add_argument("--status", action="store_true", help="Show routing readiness status")
    parser.add_argument("--role", help="Role or Superpowers skill key from models-registry.json")
    parser.add_argument("--prompt", help="Prompt text to dispatch")
    parser.add_argument("--dry-run", action="store_true", help="Print resolved route without calling API")
    args = parser.parse_args()

    if args.status or not args.role:
        return print_status()

    resolved = resolve_route(args.role)
    if args.dry_run:
        print(json.dumps(resolved, indent=2))
        return 0

    if not args.prompt:
        print("Error: --prompt is required unless --status or --dry-run is set.", file=sys.stderr)
        return 2

    res = dispatch_openrouter(args.role, args.prompt)
    content = res.get("choices", [{}])[0].get("message", {}).get("content", "")
    print(content or json.dumps(res, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
