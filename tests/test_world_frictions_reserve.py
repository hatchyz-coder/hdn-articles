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



# ---------------------------------------------------------------------------
# Synthetic template fixtures. These tests must not read a published
# article as the "template" example: rewrites legitimately turn template
# articles into original ones (batch 1: health-it-administrative-burden,
# batch 2: accessibility-convenience-for-whom), which would break the
# fixture at the next rewrite merge. The template bodies below are built
# in-test from the gate's blocklisted generic headings and shared generic
# sentences, so they fail the gate in every corpus state.
# ---------------------------------------------------------------------------

_TEMPLATE_SENTENCES = [
    "一次資料が示すのは、単純な賛否ではなく、設計の前提をどこに置くかという問いです。",
    "平均的な利用者を前提にした設計は、条件の悪い日に最も困る人を置き去りにします。",
    "KPIの改善だけを見ていると、現場で増えた手作業や待ち時間が見えなくなります。",
    "導入前と導入後を同じ物差しで見ることで、負担がどこへ移ったのかが分かります。",
    "例外の出口を用意しておくことは、通常時の設計と同じくらい重要です。",
    "構造として見る視点がなければ、個別の改善は場当たり的な対応に終わります。",
]


def _template_body(unique_sentence: str) -> str:
    s = _TEMPLATE_SENTENCES
    return (
        "## 一次資料が示すのは、単純な賛否ではない\n\n"
        + s[0] + s[1]
        + "\n\n## 「平均的な利用者」だけで設計しない\n\n"
        + s[2] + s[3]
        + "\n\n## KPIだけでは見えないものを拾う\n\n"
        + s[4] + s[5]
        + "\n\n## 最後に\n\n"
        + unique_sentence
    )


def _synthetic_entry(slug: str, title: str, tags: list[str], body: str) -> dict:
    norm = originality.normalize(body)
    entry = {
        "slug": slug,
        "title": title,
        "tags": tags,
        "body": body,
        "norm": norm,
        "grams5": originality.char_ngrams(norm, 5),
        "shingles8": originality.char_ngrams(norm, 8),
    }
    if hasattr(originality, "sentences_of"):
        entry["sentences"] = originality.sentences_of(body)
    if hasattr(originality, "topic_tokens"):
        entry["topic_tokens"] = originality.topic_tokens(title, tags)
    return entry


def _synthetic_template_corpus() -> list[dict]:
    return [
        _synthetic_entry(
            "synthetic-template-a",
            "【窓口の待ち時間は誰の負担になるのか】窓口業務と待ち時間の違和感",
            ["窓口業務", "待ち時間"],
            _template_body("窓口の待ち時間を減らす設計は、平均的な利用者だけでなく困っている人の順番も守ります。"),
        ),
        _synthetic_entry(
            "synthetic-template-b",
            "【申請書類の記入欄はなぜ増え続けるのか】申請手続きと記入負担の違和感",
            ["申請手続き", "記入負担"],
            _template_body("申請書類の記入欄を減らす設計は、平均的な利用者の手間だけでなく例外の扱いも軽くします。"),
        ),
        _synthetic_entry(
            "synthetic-template-c",
            "【電話がつながらない窓口で何が起きているのか】電話対応と窓口設計の違和感",
            ["電話対応", "窓口設計"],
            _template_body("電話対応の設計は、平均的な利用者の待ち時間だけでなく、つながらない人の不安も減らします。"),
        ),
    ]


def _synthetic_template_draft() -> str:
    # A full-length template-style draft (>= 2200 chars) of the kind the
    # reserve LLM path must never publish: generic blocklisted headings
    # and stock sentences throughout.
    sections = [
        ("一次資料が示すのは、単純な賛否ではない", 0),
        ("「平均的な利用者」だけで設計しない", 2),
        ("KPIだけでは見えないものを拾う", 4),
        ("最後に", 1),
    ]
    parts = []
    for heading, start in sections:
        body = "".join(
            _TEMPLATE_SENTENCES[(start + i) % len(_TEMPLATE_SENTENCES)]
            + f"この観点は、{heading}という見出しのもとで繰り返し確認されるべき論点です。"
            for i in range(7)
        )
        parts.append(f"## {heading}\n\n{body}")
    return "\n\n".join(parts)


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
        # A template body (blocklisted generic headings + stock sentences
        # shared with other template articles) must fail the gate. The
        # fixture is synthetic so rewrite merges cannot break it.
        result = originality.evaluate(
            title="【平均的な利用者の設計は誰を置き去りにするのか】平均的な利用者と設計の違和感",
            body=_template_body("平均的な利用者の設計を見直すことは、困っている人の順番を守る設計でもあります。"),
            tags=["平均的な利用者", "設計"],
            corpus=_synthetic_template_corpus(),
            slug="synthetic-template-candidate",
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
        template_body = _synthetic_template_draft()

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
