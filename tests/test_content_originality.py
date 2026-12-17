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

# ---------------------------------------------------------------------------
# Synthetic fixtures.
#
# The gate tests must not depend on any published article staying in a
# particular state: rewrites legitimately change verdicts (batch 1 rewrote
# health-it-administrative-burden, batch 2 rewrites
# accessibility-convenience-for-whom, ...), and a fixture pinned to a real
# article breaks CI at the next rewrite merge. All gate-behaviour tests
# therefore run against a small in-memory corpus built here. The only test
# that reads the real corpus asserts structural invariants that hold for
# every corpus state (see test_corpus_audit_invariants).
# ---------------------------------------------------------------------------

_TEMPLATE_SENTENCES = [
    "一次資料が示すのは、単純な賛否ではなく、設計の前提をどこに置くかという問いです。",
    "平均的な利用者を前提にした設計は、条件の悪い日に最も困る人を置き去りにします。",
    "KPIの改善だけを見ていると、現場で増えた手作業や待ち時間が見えなくなります。",
    "導入前と導入後を同じ物差しで見ることで、負担がどこへ移ったのかが分かります。",
    "例外の出口を用意しておくことは、通常時の設計と同じくらい重要です。",
    "構造として見る視点がなければ、個別の改善は場当たり的な対応に終わります。",
]

_EN_TEMPLATE_SENTENCES = [
    "Primary sources point to design constraints rather than a simple yes or no.",
    "Designing only for the average case leaves out the people who struggle most on a bad day.",
    "Metrics alone miss the extra manual work and waiting time that appear in daily operations.",
    "Comparing before and after with the same yardstick shows where the burden moved.",
]

_SHARED_LIBRARY_SENTENCE = (
    "返却された本が棚に戻るまでの時間は、利用者には見えない仕事の量を映します。"
)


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


def _en_template_body(unique_sentence: str) -> str:
    s = _EN_TEMPLATE_SENTENCES
    return (
        "## Primary sources are better used as design constraints\n\n"
        + s[0] + " " + s[1]
        + "\n\n## Four practical checks\n\n"
        + s[2] + " " + s[3]
        + "\n\n## Closing question\n\n"
        + unique_sentence
    )


def _entry(slug: str, title: str, tags: list[str], body: str) -> dict:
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


def _synthetic_corpus() -> list[dict]:
    return [
        _entry(
            "synthetic-template-a",
            "【窓口の待ち時間は誰の負担になるのか】窓口業務と待ち時間の違和感",
            ["窓口業務", "待ち時間"],
            _template_body("窓口の待ち時間を減らす設計は、平均的な利用者だけでなく困っている人の順番も守ります。"),
        ),
        _entry(
            "synthetic-template-b",
            "【申請書類の記入欄はなぜ増え続けるのか】申請手続きと記入負担の違和感",
            ["申請手続き", "記入負担"],
            _template_body("申請書類の記入欄を減らす設計は、平均的な利用者の手間だけでなく例外の扱いも軽くします。"),
        ),
        _entry(
            "synthetic-template-c",
            "【電話がつながらない窓口で何が起きているのか】電話対応と窓口設計の違和感",
            ["電話対応", "窓口設計"],
            _template_body("電話対応の設計は、平均的な利用者の待ち時間だけでなく、つながらない人の不安も減らします。"),
        ),
        _entry(
            "synthetic-normal-a",
            "【返却ポストの本は誰が運んでいるのか】図書館の返却と棚戻しの違和感",
            ["図書館", "返却ポスト"],
            (
                "## 朝の返却ポストを開けると\n\n"
                "図書館の返却ポストには、夜のうちに返された本が山になっています。"
                "返却ポストの本を運ぶ仕事は、開館前の静かな時間に始まります。"
                + _SHARED_LIBRARY_SENTENCE
                + "\n\n## 棚に戻るまでの仕分け\n\n"
                "図書館では返却ポストの本を分類ごとに仕分けし、傷みを確認してから棚へ戻します。"
                "返却ポストの回収時刻が遅れると、貸出中の表示が残り、次の利用者が待つことになります。\n\n"
                "## 返却の速さと棚の正確さ\n\n"
                "図書館の返却ポストは便利ですが、棚に戻るまでの正確さが伴わなければ探す時間が増えます。"
                "返却ポストの運用は、運ぶ人の手間と棚の正確さの両方で評価すべきです。"
            ),
        ),
        _entry(
            "synthetic-normal-b",
            "【予約した本が届くまでの待ち時間は誰の仕事か】図書館の予約と搬送の違和感",
            ["図書館", "予約搬送"],
            (
                "## 予約棚に並ぶ本の旅\n\n"
                "図書館の予約搬送は、別の館にある本を予約した人の館まで運ぶ仕事です。"
                "予約搬送の便が少ない地域では、図書館の予約が届くまで数日かかることがあります。"
                + _SHARED_LIBRARY_SENTENCE
                + "\n\n## 搬送便の時刻が決める待ち時間\n\n"
                "図書館の予約搬送は、搬送便の時刻と仕分けの順序で待ち時間が決まります。"
                "予約搬送の遅れは、利用者の画面では単なる待ち時間としてしか見えません。\n\n"
                "## 予約の約束を守る運用\n\n"
                "図書館の予約搬送を速くするには、便の回数だけでなく到着後の連絡まで含めた運用が要ります。"
                "予約搬送の評価は、届く速さと連絡の確実さの両方で見るべきです。"
            ),
        ),
        _entry(
            "synthetic-topic-a",
            "【現金が使えない社会で、現金しか使えない人はどうなるのか】キャッシュレス化と現金アクセスの違和感",
            ["キャッシュレス", "現金アクセス"],
            (
                "## レジで現金が断られる日\n\n"
                "キャッシュレス化が進む店では、現金アクセスを必要とする人がレジで断られる場面があります。"
                "現金アクセスは、引き出せることと払えることの両方がそろって初めて成立します。\n\n"
                "## ATMが減る地域の支払い\n\n"
                "キャッシュレス化の速さにATMの減少が重なると、現金アクセスの空白が生まれます。"
                "現金アクセスを残す設計は、キャッシュレス化と両立させるべき条件です。\n\n"
                "## 予備電源としての現金\n\n"
                "キャッシュレス決済が止まる日には、現金アクセスが支払いの予備電源になります。"
                "現金アクセスの維持は、キャッシュレス化の後退ではなく備えの設計です。"
            ),
        ),
        _entry(
            "synthetic-topic-b",
            "【現金が使えない社会で、現金しか使えない人はどうなるのか】キャッシュレス化と現金アクセスの設計",
            ["キャッシュレス", "現金アクセス"],
            (
                "## 支払い手段の選択肢を数える\n\n"
                "キャッシュレス化の議論では、現金アクセスを残す店舗がどれだけあるかが問われます。"
                "現金アクセスの有無は、地域の買い物の選択肢そのものを左右します。\n\n"
                "## 引き出しと支払いの両輪\n\n"
                "キャッシュレス化が進んでも、現金アクセスは引き出しと支払いの両輪で評価されます。"
                "現金アクセスの片方だけが残っても、支払いの自由は守られません。\n\n"
                "## 設計条件としての現金アクセス\n\n"
                "キャッシュレス化の設計条件に現金アクセスを含めることは、排除を避けるための備えです。"
                "現金アクセスを数える視点が、キャッシュレス化の議論を具体的にします。"
            ),
        ),
    ]


def _synthetic_en_corpus() -> list[dict]:
    return [
        _entry(
            "synthetic-en-template-a",
            "[Who carries the waiting time at the counter] Counter service and waiting time",
            ["counter service", "waiting time"],
            _en_template_body("Shorter queues at the counter protect the order of people who are struggling, not only the average visitor."),
        ),
        _entry(
            "synthetic-en-template-b",
            "[Why do application forms keep growing] Application procedures and form burden",
            ["application procedures", "form burden"],
            _en_template_body("Fewer fields on an application form lighten the handling of exceptions as well as the average applicant's effort."),
        ),
    ]


class ContentOriginalityGateTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.corpus = _synthetic_corpus()
        cls.en_corpus = _synthetic_en_corpus()

    def _fresh_body(self) -> str:
        return (
            "## 深夜帯の休憩の実態\n\n"
            "24時間営業のコンビニでは、深夜帯の店員の休憩が労働時間の設計に直結します。"
            "コンビニ店員の休憩が取れない夜は、労働時間の記録と実態がずれる入口になります。"
            "休憩の取り方を店舗任せにすると、労働時間の上限は紙の上だけの数字になります。"
            "深夜のコンビニで休憩を守るには、交代要員の配置まで含めた労働時間の設計が必要です。\n\n"
            "## 休憩が消える仕組み\n\n"
            "コンビニの深夜帯は来客が不規則で、休憩の開始時刻が後ろ倒しになりがちです。"
            "労働時間の集計では休憩として扱われていても、店員が実際に休めていない夜があります。"
            "休憩の記録と実態のずれは、コンビニの労働時間管理で最初に点検すべき場所です。"
            "深夜帯の休憩を確保できない店舗では、労働時間の上限そのものが形骸化します。\n\n"
            "## 休憩を守る設計\n\n"
            "コンビニ店員の休憩は、労働時間の上限を守るための前提条件として設計すべきです。"
            "休憩に入れない夜が続く店舗では、労働時間の記録方法から見直す必要があります。"
            "深夜のコンビニで休憩を守ることは、店員の健康と店舗の運営の両方を守ることです。"
        )

    def _fresh_body_with(self, extra_sentence: str) -> str:
        marker = "## 休憩が消える仕組み"
        return self._fresh_body().replace(
            marker, extra_sentence + "\n\n" + marker, 1
        )

    def test_template_article_fails_gate(self):
        result = originality.evaluate(
            title="【平均的な利用者の設計は誰を置き去りにするのか】平均的な利用者と設計の違和感",
            body=_template_body("平均的な利用者の設計を見直すことは、困っている人の順番を守る設計でもあります。"),
            tags=["平均的な利用者", "設計"],
            corpus=self.corpus,
            slug="synthetic-template-candidate",
            en_body=_en_template_body("Reviewing the average-case design also protects the place of people who are struggling."),
            en_corpus=self.en_corpus,
        )
        self.assertFalse(result["passed"])
        self.assertGreaterEqual(result["metrics"]["max_jaccard5"], 0.30)
        self.assertGreaterEqual(result["metrics"]["boilerplate_ratio"], 0.30)
        self.assertGreaterEqual(len(result["metrics"]["blocked_headings"]), 2)
        self.assertGreaterEqual(result["metrics"]["en_max_jaccard5"], 0.30)

    def test_normal_article_passes_gate(self):
        result = originality.evaluate(
            title="【深夜のコンビニ店員の休憩は守られているか】24時間営業と労働時間の違和感",
            body=self._fresh_body(),
            tags=["コンビニ", "労働時間"],
            corpus=self.corpus,
            slug="synthetic-normal-candidate",
        )
        self.assertTrue(result["passed"], result["failures"])
        self.assertLess(result["metrics"]["max_jaccard5"], 0.20)
        self.assertLess(result["metrics"]["boilerplate_ratio"], 0.25)

    def test_identical_en_body_fails_gate(self):
        en_template = next(
            c for c in self.en_corpus if c["slug"] == "synthetic-en-template-a"
        )
        result = originality.evaluate(
            title="【深夜のコンビニ店員の休憩は守られているか】24時間営業と労働時間の違和感",
            body=self._fresh_body(),
            tags=["コンビニ", "労働時間"],
            corpus=self.corpus,
            slug="synthetic-en-candidate",
            en_body=en_template["body"],
            en_corpus=self.en_corpus,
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
            slug="synthetic-drift-candidate",
        )
        self.assertFalse(result["passed"])
        self.assertTrue(
            any("theme coverage" in f for f in result["failures"]),
            result["failures"],
        )

    def test_single_blocklisted_heading_only_warns(self):
        body = (
            "## 深夜帯の休憩の実態\n\n"
            + "24時間営業のコンビニでは、深夜帯の店員の休憩が労働時間の設計に直結します。"
              "コンビニ店員の休憩が取れない夜は、労働時間の記録と実態がずれる入口になります。" * 8
            + "\n\n## 最後に\n\n"
            + "コンビニ店員の休憩を守ることは、労働時間の管理そのものを守ることです。" * 4
        )
        result = originality.evaluate(
            title="【深夜のコンビニ店員の休憩は守られているか】24時間営業と労働時間の違和感",
            body=body,
            tags=["コンビニ", "労働時間"],
            corpus=self.corpus,
            slug="synthetic-single-heading-candidate",
        )
        self.assertTrue(result["passed"], result["failures"])
        self.assertTrue(any("blocklisted" in w for w in result["warnings"]))

    def test_sentence_reuse_fails_gate(self):
        result = originality.evaluate(
            title="【深夜のコンビニ店員の休憩は守られているか】24時間営業と労働時間の違和感",
            body=self._fresh_body_with(_SHARED_LIBRARY_SENTENCE),
            tags=["コンビニ", "労働時間"],
            corpus=self.corpus,
            slug="synthetic-sentence-reuse-candidate",
        )
        self.assertFalse(result["passed"])
        self.assertTrue(
            any("reused verbatim" in f for f in result["failures"]),
            result["failures"],
        )
        self.assertGreaterEqual(result["metrics"]["shared_sentence_count"], 1)

    def test_quoted_sentence_only_warns(self):
        result = originality.evaluate(
            title="【深夜のコンビニ店員の休憩は守られているか】24時間営業と労働時間の違和感",
            body=self._fresh_body_with(f"「{_SHARED_LIBRARY_SENTENCE}」"),
            tags=["コンビニ", "労働時間"],
            corpus=self.corpus,
            slug="synthetic-quoted-sentence-candidate",
        )
        self.assertTrue(result["passed"], result["failures"])
        self.assertTrue(
            any("quoted sentence" in w for w in result["warnings"]),
            result["warnings"],
        )

    def test_topic_duplication_fails_for_new_article(self):
        topic_a = next(
            c for c in self.corpus if c["slug"] == "synthetic-topic-a"
        )
        topic_b = next(
            c for c in self.corpus if c["slug"] == "synthetic-topic-b"
        )
        result = originality.evaluate(
            title=topic_a["title"],
            body=topic_b["body"],
            tags=topic_a["tags"],
            corpus=self.corpus,
            slug="synthetic-topic-duplicate-candidate",
        )
        self.assertFalse(result["passed"])
        self.assertTrue(
            any("topic similarity" in f for f in result["failures"]),
            result["failures"],
        )

    def test_topic_duplication_warns_for_rewrite(self):
        # synthetic-topic-b's title is fail-level similar to
        # synthetic-topic-a's. A rewrite keeps the title, so the topic
        # finding must warn, not fail.
        topic_b = next(
            c for c in self.corpus if c["slug"] == "synthetic-topic-b"
        )
        revised = (
            topic_b["body"]
            + "\n\n現金アクセスの点検は、店舗の受付と引き出しの両方を同じ表で見ることから始まります。\n"
        )
        result = originality.evaluate(
            title=topic_b["title"],
            body=revised,
            tags=topic_b["tags"],
            corpus=self.corpus,
            slug="synthetic-topic-b",
        )
        self.assertTrue(result["passed"], result["failures"])
        self.assertFalse(
            any("topic similarity" in f for f in result["failures"]),
            result["failures"],
        )
        self.assertTrue(
            any(
                "pre-existing" in w and "topic similarity" in w
                for w in result["warnings"]
            ),
            result["warnings"],
        )

    def test_preexisting_shared_sentence_warns(self):
        # synthetic-normal-a shares one sentence with synthetic-normal-b.
        # Evaluating it unchanged must warn, not fail: pre-existing
        # sharing is fixed when the article is next revised.
        normal_a = next(
            c for c in self.corpus if c["slug"] == "synthetic-normal-a"
        )
        result = originality.evaluate(
            title=normal_a["title"],
            body=normal_a["body"],
            tags=normal_a["tags"],
            corpus=self.corpus,
            slug="synthetic-normal-a",
        )
        self.assertTrue(result["passed"], result["failures"])
        self.assertGreaterEqual(result["metrics"]["shared_sentence_count"], 1)
        self.assertTrue(
            any(
                "pre-existing" in w and "reused verbatim" in w
                for w in result["warnings"]
            ),
            result["warnings"],
        )

    def test_corpus_audit_invariants(self):
        # Structural invariants over the real corpus. These hold regardless
        # of which articles have been rewritten, so rewrite merges never
        # break this test:
        # - verdict counts cover every article;
        # - every severe article fails the gate (the gate catches all
        #   template-grade duplication);
        # - no ok article fails the gate without concrete template
        #   residue (blocklisted headings / verbatim shared sentences) or
        #   an EN-only failure — see the reason-based guard below;
        # - at least one ok article passes (the gate is not failing
        #   everything).
        report = originality.corpus_audit(ARTICLE_DIR, EN_DIR)
        self.assertGreaterEqual(report["articles"], 130)
        self.assertEqual(sum(report["verdicts"].values()), report["articles"])
        self.assertLessEqual(set(report["verdicts"]), {"severe", "rewrite", "ok"})
        self.assertEqual(
            report["gate_failures"],
            sum(1 for r in report["rows"] if not r["gate_passed"]),
        )
        severe_passing = [
            r["slug"] for r in report["rows"]
            if r["verdict"] == "severe" and r["gate_passed"]
        ]
        self.assertEqual(severe_passing, [])
        # An ok-verdict article may still fail the gate when it carries
        # concrete template residue the verdict does not measure: as
        # template siblings are rewritten, a remaining template article's
        # boilerplate ratio collapses (verdict flips to ok) while its
        # blocklisted generic headings remain, and the gate correctly
        # keeps failing it until its own rewrite lands. The guard is
        # therefore reason-based, not slug-based: an ok article with no
        # residue signal (fewer than 2 blocklisted headings in JA and EN,
        # no verbatim shared sentences) and no EN-only failure must pass.
        for row in report["rows"]:
            if row["verdict"] != "ok" or row["gate_passed"]:
                continue
            residue = (
                len(row.get("blocked_headings", [])) >= 2
                or len(row.get("en_blocked_headings", [])) >= 2
                or row.get("shared_sentence_count", 0) > 0
                or row.get("en_shared_sentence_count", 0) > 0
            )
            en_only = all(f.startswith("EN ") for f in row["failures"])
            self.assertTrue(
                residue or en_only,
                f"{row['slug']}: ok verdict but gate failed without "
                f"template residue: {row['failures']}",
            )
        self.assertTrue(
            any(r["verdict"] == "ok" and r["gate_passed"] for r in report["rows"])
        )
        # The strict audit also reports sentence-level and topic-level
        # duplication across the corpus. Counts shrink as rewrites land,
        # so only their presence and shape are invariant.
        self.assertIsInstance(report["sentence_duplication_pairs"], int)
        self.assertGreaterEqual(report["sentence_duplication_pairs"], 0)
        self.assertIsInstance(report["topic_duplication_pairs"], list)
        # The corpus audit also scans social derivatives for shared
        # sentences. Counts shrink as social rewrites land, so only the
        # shape is invariant.
        self.assertIn("social", report)
        self.assertIsInstance(report["social"]["shared_sentence_count"], int)
        self.assertGreaterEqual(report["social"]["shared_sentence_count"], 0)
        self.assertIsInstance(report["social"]["shared_pairs"], list)


class SocialOriginalityAuditTests(unittest.TestCase):
    """Social derivative reuse checks run on synthetic fixture files.

    The 2026-12-16 social audit found template sentences shared across
    social/<slug>/*.md files because derivatives were never checked.
    These tests pin the corpus-audit social scan without depending on
    any real social file's current state.
    """

    def _write_social(self, root: pathlib.Path, slug: str, name: str, text: str) -> None:
        path = root / slug / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def test_shared_social_sentence_is_detected(self):
        import tempfile

        shared = "窓口の待ち時間を減らす設計は、困っている人の順番も守ります。"
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            self._write_social(root, "slug-a", "facebook.md", f"【待ち時間の話】\n\n{shared}\n\n記事はこちら\nhttps://example.com/a/\n")
            self._write_social(root, "slug-b", "facebook.md", f"【順番の話】\n\n{shared}\n\n記事はこちら\nhttps://example.com/b/\n")
            report = originality.social_audit(root)
        self.assertEqual(report["shared_sentence_count"], 1)
        self.assertEqual(report["shared_pair_count"], 1)
        self.assertEqual(report["files_checked"], 2)
        self.assertEqual(report["slugs_checked"], 2)
        self.assertEqual(
            report["shared_pairs"], [["slug-a/facebook.md", "slug-b/facebook.md"]]
        )

    def test_unique_social_sentences_pass(self):
        import tempfile

        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            self._write_social(
                root, "slug-a", "x.md",
                "【返却ポストの話】\n返却ポストの本を運ぶ仕事は、開館前の静かな時間に始まります。\n",
            )
            self._write_social(
                root, "slug-b", "x.md",
                "【予約棚の話】\n予約棚に並ぶ本の背表紙は、受け取りを待つ人の名前を隠しています。\n",
            )
            report = originality.social_audit(root)
        self.assertEqual(report["shared_sentence_count"], 0)
        self.assertEqual(report["shared_pair_count"], 0)

    def test_structural_lines_are_excluded(self):
        import tempfile

        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            for slug in ("slug-a", "slug-b"):
                self._write_social(
                    root, slug, "linkedin.md",
                    f"【題名 / Title】\n\n{slug}だけの固有の本文がここに続きます。\n\n"
                    "English follows below.\n\n"
                    "記事はこちら\nhttps://example.com/x/\n\n#世界の違和感 #業務設計\n",
                )
            report = originality.social_audit(root)
        self.assertEqual(report["shared_sentence_count"], 0)

    def test_same_file_repetition_is_not_cross_file_reuse(self):
        import tempfile

        repeated = "同じファイルの中で繰り返される文は、ファイル間の再利用ではありません。"
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            self._write_social(root, "slug-a", "note.md", f"【題名】\n\n{repeated}\n\n{repeated}\n")
            report = originality.social_audit(root)
        self.assertEqual(report["shared_sentence_count"], 0)


if __name__ == "__main__":
    unittest.main()
