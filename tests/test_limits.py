"""Guard tests for ARA 24.

Config/settings are never imported (they read environment secrets);
the demo connector is exercised in isolation and the rest is pinned
structurally: demo-by-default, fail-closed production connectors,
API-key auth in production, timezone-required scheduling.
"""
import ast
import unittest
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PKG = ROOT / "ara24"


def read(*parts):
    return PKG.joinpath(*parts).read_text(encoding="utf-8")


@dataclass
class DeliveryResult:
    external_id: str
    status: str
    details: dict


def load_demo_connector():
    source = read("connectors", "demo.py")
    tree = ast.parse(source)
    nodes = [n for n in tree.body if isinstance(n, ast.ClassDef) and n.name == "DemoConnector"]
    ns = {"datetime": datetime, "timezone": timezone, "DeliveryResult": DeliveryResult}
    exec(compile(ast.Module(body=nodes, type_ignores=[]), "demo.py", "exec"), ns)
    return ns["DemoConnector"]


class DemoConnectorTests(unittest.TestCase):
    def test_publish_is_simulated_and_contacts_nobody(self):
        result = load_demo_connector()("instagram").publish("olá", "https://example.com/a.png")
        self.assertEqual(result.status, "simulated")
        self.assertTrue(result.external_id.startswith("demo-instagram-"))
        self.assertEqual(result.details["mode"], "demo")
        self.assertIn("Nenhuma rede social foi contatada", result.details["message"])
        self.assertTrue(result.details["media_attached"])

    def test_media_flag_false_without_url(self):
        result = load_demo_connector()("x").publish("oi")
        self.assertFalse(result.details["media_attached"])


class StructuralGuardTests(unittest.TestCase):
    def test_demo_mode_is_the_default(self):
        self.assertIn("demo_mode: bool = True", read("config.py"))

    def test_production_connectors_fail_closed(self):
        source = read("connectors", "__init__.py")
        self.assertIn("if settings.demo_mode:", source)
        self.assertIn("raise NotConfigured", source)

    def test_production_requires_real_api_key(self):
        source = read("main.py")
        self.assertIn('settings.app_env == "production"', source)
        self.assertIn('settings.api_key == "change-me"', source)
        self.assertIn("401", source)

    def test_scheduling_requires_timezone_and_list_is_capped(self):
        source = read("main.py")
        self.assertIn("scheduled.tzinfo is None", source)
        self.assertIn("422", source)
        self.assertIn(".limit(100)", source)

    def test_schema_caps(self):
        source = read("schemas.py")
        self.assertIn("max_length=5000", source)
        self.assertIn("max_length=500", source)
        self.assertIn('Literal["instagram", "x", "whatsapp", "tiktok"]', source)

    def test_drafts_always_require_review_and_env_is_ignored(self):
        self.assertIn('"requires_review": True', read("services", "content.py"))
        self.assertIn(".env", (ROOT / ".gitignore").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
