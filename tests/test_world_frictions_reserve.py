import json
import pathlib
import sys
import unittest
from unittest import mock

ROOT = pathlib.Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

import world_frictions_reserve as reserve
import generate_world_frictions as core
import check_content_originality as originality


class WorldFrictionsReserveTests(unittest.TestCase):
    def test_provider_independent_reserve_inventory_is_replenished(self):
        paths = sorted((ROOT / "fallback" / "world-frictions").glob("*.json"))
        self.assertGreaterEqual(len(paths), 13)
        unused = len(reserve.unused_specs())
        self.assertEqual(reserve.reserve_health(unused), "healthy")

    def test_every_reserve_passes_static_brief_contract(self):
        paths = sorted((ROOT / "fallback" / "world-frictions").glob("*.json"))
        for path in paths:
            spec = json.loads(path.read_text(encoding="utf-8"))
            brief, sources = reserve.validate_spec(spec, check_duplicate=False)
            self.assertEqual(brief["slug"], spec["slug"], path.name)
            self.assertEqual(len(sources), 3, path.name)
            self.assertTrue(all(x["url"].startswith("https://") for x in sources), path.name)
            self.assertTrue(any(x["kind"] in {"primary", "research"} for x in sources), path.name)
            framing = brief["editorial_framing"]
            for field in ("topic", "tension", "question", "practice", "lens"):
                self.assertTrue(str(framing[field]).strip(), f"{path.name}:{field}")

    def test_every_unused_reserve_is_not_duplicate_of_published_world_frictions(self):
        rows = reserve.unused_specs()
        self.assertEqual(reserve.reserve_health(len(rows)), "healthy")
        for path, spec in rows:
            brief, sources = reserve.validate_spec(spec, check_duplicate=True)
            self.assertTrue(brief["publish"], path.name)
            self.assertEqual(len(sources), 3, path.name)

    def test_unused_reserves_are_held_and_never_materialize(self):
        # 2026-12-15 audit freeze: every unused spec is held, so the reserve
        # path must skip cleanly and write no article files.
        self.assertEqual(reserve.publishable_specs(), [])
        for _path, spec in reserve.unused_specs():
            self.assertTrue(reserve.is_held(spec), spec["slug"])
        before = {p.name for p in core.ARTICLE_DIR.glob("*.md")}
        with mock.patch.object(core, "write_bundle") as write_bundle:
            result = reserve.materialize_reserve("test_trigger")
        self.assertFalse(result["publish"])
        self.assertEqual(result["reason"], "world_frictions_reserve_held")
        write_bundle.assert_not_called()
        after = {p.name for p in core.ARTICLE_DIR.glob("*.md")}
        self.assertEqual(before, after)

    def test_template_body_is_rejected_by_originality_gate(self):
        # The published reserve article body (fixed 10-section template) must
        # fail the gate even when its own slug is excluded from the corpus.
        path = core.ARTICLE_DIR / "health-it-administrative-burden.md"
        text = path.read_text(encoding="utf-8")
        fm = originality.parse_frontmatter(text)
        result = originality.evaluate(
            title=fm["title"],
            body=originality.split_body(text),
            tags=fm["tags"],
            corpus=originality.load_corpus(core.ARTICLE_DIR),
            slug=path.stem,
        )
        self.assertFalse(result["passed"])
        self.assertGreaterEqual(result["metrics"]["max_jaccard5"], 0.30)
        self.assertGreaterEqual(len(result["metrics"]["blocked_headings"]), 2)

    def test_llm_brief_candidate_failing_gate_is_not_published(self):
        # Simulate an unheld spec whose LLM draft comes back as template
        # prose: materialize must skip instead of publishing.
        spec = json.loads(
            (ROOT / "fallback" / "world-frictions" / "kpi-dashboard-behavior-distortion.json")
            .read_text(encoding="utf-8")
        )
        spec.pop("held", None)
        template_text = (core.ARTICLE_DIR / "health-it-administrative-burden.md").read_text(encoding="utf-8")
        template_body = originality.split_body(template_text)

        def fake_call_openai(*, model, instructions, input_text, max_output_tokens, web_search):
            payload = json.loads(input_text)
            if "canonical" in payload.get("output", {}):
                return ({
                    "canonical": {
                        "title": spec["title"],
                        "social_title": spec["social_title"],
                        "description": spec["description"],
                        "category": "世界の違和感",
                        "tags": spec["tags"],
                        "content_type": "opinion",
                        "summary": spec["summary"],
                        "body_markdown": template_body,
                        "sources": spec["sources"],
                    },
                    "english_canonical": {
                        "title": spec["title_en"],
                        "social_title": spec["social_title_en"],
                        "description": spec["description_en"],
                        "category": "World Frictions",
                        "tags": spec["tags_en"],
                        "summary": spec["summary_en"],
                        "body_markdown": "English body. " * 200,
                        "sources": spec["sources"],
                    },
                }, {})
            return ({
                "note": "note text",
                "linkedin_newsletter": "newsletter text",
                "linkedin_post": "post text",
                "facebook": "【test】" + "x" * 1300,
                "x": "x text",
                "reposts": ["a", "b", "c"],
            }, {})

        with mock.patch.object(reserve, "unused_specs", return_value=[(pathlib.Path("spec.json"), spec)]), \
             mock.patch.object(core, "call_openai", fake_call_openai), \
             mock.patch.object(core, "write_bundle") as write_bundle:
            result = reserve.materialize_reserve("test_trigger")
        self.assertFalse(result["publish"])
        self.assertEqual(result["reason"], "world_frictions_reserve_unavailable")
        write_bundle.assert_not_called()

    def test_reserve_health_contract(self):
        self.assertEqual(reserve.reserve_health(8), "healthy")
        self.assertEqual(reserve.reserve_health(6), "healthy")
        self.assertEqual(reserve.reserve_health(5), "warning")
        self.assertEqual(reserve.reserve_health(3), "warning")
        self.assertEqual(reserve.reserve_health(2), "critical")
        self.assertEqual(reserve.reserve_health(0), "critical")

    def test_runtime_fallback_is_wired_into_multillm_runner(self):
        text = (SCRIPTS / "generate_world_frictions_multillm.py").read_text(encoding="utf-8")
        self.assertIn("PROVIDER_UNAVAILABLE_USING_RESERVE", text)
        self.assertIn("FRESH_PATH_UNAVAILABLE_USING_RESERVE", text)
        self.assertIn("reserve.materialize_reserve", text)
        self.assertIn("capture_outputs", text)
        self.assertNotIn("SKIP_PROVIDER_UNAVAILABLE", text)

    def test_workflow_exposes_reserve_inventory(self):
        text = (ROOT / ".github/workflows/world-frictions-auto-publish.yml").read_text(encoding="utf-8")
        self.assertIn("Report World Frictions reserve inventory", text)
        self.assertIn("reserve_remaining", text)
        self.assertIn("reserve_health", text)
        self.assertIn("fallback/world-frictions/**", text)


if __name__ == "__main__":
    unittest.main()
