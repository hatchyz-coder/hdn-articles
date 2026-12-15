import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

import check_content_originality as originality

ARTICLE_DIR = ROOT / "src" / "content" / "articles"
EN_DIR = ROOT / "src" / "content" / "articles-en"


def load(slug: str, en: bool = False):
    path = (EN_DIR if en else ARTICLE_DIR) / f"{slug}.md"
    text = path.read_text(encoding="utf-8")
    return originality.parse_frontmatter(text), originality.split_body(text)


class ContentOriginalityGateTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.corpus = originality.load_corpus(ARTICLE_DIR)
        cls.en_corpus = originality.load_corpus(EN_DIR)

    def evaluate_slug(self, slug: str):
        fm, body = load(slug)
        en_fm, en_body = load(slug, en=True)
        return originality.evaluate(
            title=fm["title"], body=body, tags=fm["tags"],
            corpus=self.corpus, slug=slug,
            en_title=en_fm["title"], en_body=en_body, en_tags=en_fm["tags"],
            en_corpus=self.en_corpus,
        )

    def test_template_article_fails_gate(self):
        result = self.evaluate_slug("health-it-administrative-burden")
        self.assertFalse(result["passed"])
        self.assertGreaterEqual(result["metrics"]["max_jaccard5"], 0.30)
        self.assertGreaterEqual(result["metrics"]["boilerplate_ratio"], 0.30)
        self.assertGreaterEqual(len(result["metrics"]["blocked_headings"]), 2)
        self.assertGreaterEqual(result["metrics"]["en_max_jaccard5"], 0.30)

    def test_normal_article_passes_gate(self):
        result = self.evaluate_slug("lhub-handmade-ec-unified-management")
        self.assertTrue(result["passed"], result["failures"])
        self.assertLess(result["metrics"]["max_jaccard5"], 0.20)
        self.assertLess(result["metrics"]["boilerplate_ratio"], 0.25)

    def test_identical_en_body_fails_gate(self):
        fm, body = load("lhub-handmade-ec-unified-management")
        _en_fm, template_en_body = load("lhub-reserve-auto-response", en=True)
        result = originality.evaluate(
            title=fm["title"], body=body, tags=fm["tags"],
            corpus=self.corpus, slug="brand-new-candidate",
            en_body=template_en_body, en_corpus=self.en_corpus,
        )
        self.assertFalse(result["passed"])
        self.assertGreaterEqual(result["metrics"]["en_max_jaccard5"], 0.30)

    def test_title_drift_fails_gate(self):
        body = (
            "## 制度の一般論\n\n"
            + "制度の設計では関係者の合意形成が重要です。手続きの透明性を確保し、"
              "運用の継続性を担保することが求められます。関係部署との調整を重ね、"
              "記録を残すことで後日の検証に耐える運用が可能になります。" * 6
        )
        result = originality.evaluate(
            title="【現金が使えない社会で、現金しか使えない人はどうなるのか】キャッシュレス化と現金アクセスの違和感",
            body=body,
            tags=["キャッシュレス", "現金アクセス"],
            corpus=self.corpus,
            slug="drift-candidate",
        )
        self.assertFalse(result["passed"])
        self.assertTrue(
            any("theme coverage" in f for f in result["failures"]),
            result["failures"],
        )

    def test_single_blocklisted_heading_only_warns(self):
        body = (
            "## 現金アクセスの現状\n\n"
            + "キャッシュレス決済が広がる一方で、現金アクセスの維持は地域の生活基盤です。"
              "現金しか使えない人の支払い手段をどう守るかが、キャッシュレス化の設計課題です。" * 8
            + "\n\n## 最後に\n\n"
            + "現金アクセスの確保は、キャッシュレス化と両立させるべき設計条件です。" * 4
        )
        result = originality.evaluate(
            title="【現金が使えない社会で、現金しか使えない人はどうなるのか】キャッシュレス化と現金アクセスの違和感",
            body=body,
            tags=["キャッシュレス", "現金アクセス"],
            corpus=self.corpus,
            slug="single-heading-candidate",
        )
        self.assertTrue(result["passed"], result["failures"])
        self.assertTrue(any("blocklisted" in w for w in result["warnings"]))

    def test_corpus_audit_matches_20261215_baseline(self):
        report = originality.corpus_audit(ARTICLE_DIR, EN_DIR)
        self.assertGreaterEqual(report["articles"], 130)
        by_slug = {r["slug"]: r for r in report["rows"]}
        self.assertEqual(by_slug["health-it-administrative-burden"]["verdict"], "severe")
        self.assertFalse(by_slug["health-it-administrative-burden"]["gate_passed"])
        self.assertEqual(by_slug["lhub-handmade-ec-unified-management"]["verdict"], "ok")
        self.assertTrue(by_slug["lhub-handmade-ec-unified-management"]["gate_passed"])
        # No article judged ok may fail the gate (false-positive guard).
        false_positives = [
            r["slug"] for r in report["rows"]
            if r["verdict"] == "ok" and not r["gate_passed"]
        ]
        self.assertEqual(false_positives, [])


if __name__ == "__main__":
    unittest.main()
