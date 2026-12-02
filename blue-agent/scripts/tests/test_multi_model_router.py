#!/usr/bin/env python3
"""Unit tests for multi_model_router.py (offline, deterministic)."""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parents[1]
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import multi_model_router as router


class TestMultiModelRouter(unittest.TestCase):
    def test_resolve_role_and_skill(self):
        reg = router.load_registry()
        coding = router.resolve_route("heavy_fullstack_coding", reg)
        self.assertEqual(coding["openrouter_api_model"], "poolside/laguna-s-2.1:free")
        self.assertEqual(coding["antigravity_native_tier"], "inherit")

        review = router.resolve_route("requesting-code-review", reg)
        self.assertEqual(review["openrouter_api_model"], "nvidia/nemotron-3-ultra-550b:free")

    def test_non_openrouter_route_rejected_for_openrouter_dispatch(self):
        reg = router.load_registry()
        with self.assertRaises(ValueError):
            router.dispatch_openrouter("task_triage_and_classification", "hello", api_key="sk-test", registry=reg)

    def test_missing_api_key_fails_loudly(self):
        reg = router.load_registry()
        with self.assertRaises(RuntimeError):
            router.dispatch_openrouter("heavy_fullstack_coding", "hello", api_key="", registry=reg)

    def test_mocked_openrouter_dispatch(self):
        reg = router.load_registry()
        captured = {}

        def fake_transport(req, timeout):
            captured["url"] = req.full_url
            captured["auth"] = req.headers.get("Authorization")
            captured["body"] = json.loads(req.data.decode("utf-8"))
            captured["timeout"] = timeout
            return {"choices": [{"message": {"content": "OK"}}]}

        out = router.dispatch_openrouter(
            "deep_security_and_edge_cases",
            "Audit race condition",
            api_key="sk-fake-123",
            registry=reg,
            transport=fake_transport,
            timeout_sec=15,
        )
        self.assertEqual(out["choices"][0]["message"]["content"], "OK")
        self.assertEqual(captured["url"], router.OPENROUTER_ENDPOINT)
        self.assertEqual(captured["auth"], "Bearer sk-fake-123")
        self.assertEqual(captured["body"]["model"], "nvidia/nemotron-3-ultra-550b:free")
        self.assertEqual(captured["timeout"], 15)

    def test_load_env_file_handles_crlf_and_quotes(self):
        with tempfile.TemporaryDirectory() as tmp:
            env_file = Path(tmp) / ".env"
            env_file.write_bytes(b"NOTION_TOKEN=secret_abc\r\nOPENROUTER_API_KEY=\r\nQUOTED=\"val_123\"\r\n")
            parsed = router.load_env_file(env_file)
            self.assertEqual(parsed["NOTION_TOKEN"], "secret_abc")
            self.assertNotIn("OPENROUTER_API_KEY", parsed)
            self.assertEqual(parsed["QUOTED"], "val_123")


if __name__ == "__main__":
    result = unittest.main(verbosity=1, exit=False)
    if result.result.wasSuccessful():
        print("PASS: test_multi_model_router")
        sys.exit(0)
    sys.exit(1)
