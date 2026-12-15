#!/usr/bin/env python3
"""Content originality gate for HDN Articles.

Blocks publication of template-generated near-duplicate articles. The method
mirrors the 2026-12-15 corpus audit (see the audit report for calibration):

- character 5-gram Jaccard similarity against every published article
- boilerplate ratio: share of character 8-grams shared with >=2 other articles
- theme coverage: share of ~400-char body blocks that mention a theme term
  derived from the title/tags (overall and latter half)
- generic-heading blocklist (template headings identified by the audit)
- English mirror: Jaccard against the EN corpus + EN heading blocklist

Thresholds are calibrated on the audited corpus, whose distribution is
bimodal: legitimate articles stay at Jaccard <= 0.09 / boilerplate <= 0.19,
while template articles sit at Jaccard >= 0.64 / boilerplate >= 0.74.

Usage:
  # Gate one candidate file (exit 1 when it fails)
  python scripts/check_content_originality.py src/content/articles/<slug>.md \
      --en-file src/content/articles-en/<slug>.md

  # Weekly corpus audit (record-only unless --strict)
  python scripts/check_content_originality.py --corpus-audit \
      --report reports/originality-audit.json
"""
from __future__ import annotations

import argparse
import json
import re
import unicodedata
from collections import Counter
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_ARTICLE_DIR = ROOT / "src" / "content" / "articles"
DEFAULT_EN_DIR = ROOT / "src" / "content" / "articles-en"

# Fail thresholds (publication blocked). Warn bands surface quality targets
# without blocking: boilerplate < 0.25, theme coverage >= 0.75.
JACCARD_FAIL = 0.30
JACCARD_WARN = 0.20
BOILERPLATE_FAIL = 0.30
BOILERPLATE_WARN = 0.25
THEME_COVERAGE_FAIL = 0.50
THEME_COVERAGE_WARN = 0.75
LATTER_COVERAGE_FAIL = 0.25
LATTER_COVERAGE_WARN = 0.50
EN_JACCARD_FAIL = 0.30
EN_JACCARD_WARN = 0.20
# Template articles carry 4-13 blocklisted headings; a single coincidental
# generic heading (e.g. a closing heading) only warns.
BLOCKLIST_FAIL_HITS = 2

# Template headings identified by the 2026-12-15 audit: headings used by >=3
# articles of which >=80% were judged template-generated. Structural headings
# (FAQ, references, source lists) are intentionally not listed.
BLOCKED_HEADINGS_JA = {
    "担当者を決める", "次の行動を一つずつ決める", "運営側の都合をそのまま見せない",
    "例外の出口を先につくる", "「自動化できるか」より「任せてよいか」", "一度に完成させない",
    "見るべきものは派手な数字だけではない", "文章は「説明」より「行動」を中心にする",
    "担当者が休んでも回るかを確認する", "利用者の視点で一度通してみる", "個人情報を増やさない",
    "公式情報と現場設計を分ける", "変更履歴を残す", "小さな摩擦を一つ消す",
    "違和感は、便利さの反対側にある", "問題は機能ではなく、負担の配分",
    "一次資料が示すのは、単純な賛否ではない", "「平均的な利用者」だけで設計しない",
    "自動化の外側に、人の仕事が残る", "実務で見るべき四つの点", "KPIだけでは見えないものを拾う",
    "導入前と導入後を同じ物差しで見る", "構造として見る", "最後に",
    "実際の困りごと", "受け取る情報を限定する", "受付と確定の境目", "専門判断を切り離す",
    "確認中の連絡", "同じ質問を繰り返させない", "失敗時の出口", "窓口を閉じ込めない",
    "サービス仕様を確認する", "利用者向けの短い文例", "内部での検証", "安全側の対応",
    "改訂しやすい形へ", "結び：次の行動を示す", "最終確認",
    "なぜこの業務を整理するのか", "利用者の立場から確認する", "受付と確定を混同しない",
    "必要な情報を絞る", "不確定な説明を残さない", "案内の言葉をそろえる", "例外時の連絡先",
    "引き継ぐ記録", "個人情報と本人の意思", "製品機能を前提にしない", "行き違いを訂正する",
    "実際の対応で見直す", "負担の置き場所を見る", "説明が難しい時の基準", "継続的な改善",
    "その小さな往復、本当に必要でしょうか", "LHubを「機能」ではなく「流れ」で見る",
    "まず一つだけ整える", "明日から変えられるのは、ひとつの摩擦です",
    "「あとでやる」が積み上がる前に", "機能ではなく、流れを変える", "まず小さく設計する",
    "便利さは「作業が一つ消える」ことから始まる",
    "問題を具体的に捉える", "最初に確認する情報", "利用者から見える状態", "内部の責任者を決める",
    "未確定事項の伝え方", "複数チャネルの整合", "訂正と変更履歴", "本人確認と情報保護",
    "例外対応を先に設計", "自動化の範囲", "説明文を試してみる", "担当交代での確認",
    "測定する指標", "誤りが起きた後", "運用開始前のチェック", "改善を続ける",
    "目的を整理する", "利用者の最初の理解", "受付段階の区別", "情報を最小限にする",
    "責任者を明示する", "未確認の事項を残す", "利用者への短い案内", "引き継ぐ情報",
    "対応できない場合", "個人情報の扱い", "実装する前の確認", "行き違いを防ぐ",
    "現場からの修正提案", "改訂後の確認", "実行前のチェック", "継続して点検する",
}
BLOCKED_HEADINGS_EN = {
    "Keep the human work human", "Start with the moment of friction",
    "Design one next action", "Plan the exception path", "Measure operational friction",
    "Keep product claims separate from workflow design",
    "Friction often sits on the other side of convenience",
    "The real question is where the work goes",
    "Primary sources are better used as design constraints",
    "Do not design only for the average case",
    "Automation changes work more often than it removes work",
    "Four practical checks", "Measure the work that metrics miss",
    "Look at the structure, not only the tool", "Closing question",
    "The operational boundary", "Ownership and verification",
    "Human judgment and privacy", "Handoff and correction", "Product capability",
    "Continuous improvement", "The operational objective", "Avoid assumptions",
    "Privacy and minimum data", "Assign ownership", "Exceptions and correction",
    "Use tools responsibly", "Improve with evidence",
    "Start with the repeated friction", "Design the flow before configuring the tool",
    "Keep exceptions human", "Improve from real questions",
    "Start with real operational friction", "Design the workflow before the screen",
    "Make convenience visible", "What is the operational problem?",
    "Understand the patient's experience", "Keep the necessary information limited",
    "Clarify ownership", "Align the channels", "Provide a human escalation path",
    "Verify rather than assume success", "Review before use",
    "Accurate communication", "Privacy and medical judgment",
    "Verify product features", "Improve after use",
}

STOP_CHUNKS = {
    "違和感", "世界の違和感", "こと", "もの", "ため", "よう", "これ", "それ",
    "する", "なる", "ある", "いる", "できる", "考える", "について", "とは",
    "なぜ", "どう", "なのか", "のか", "から", "まで", "より", "ほど",
}


def normalize(text: str) -> str:
    text = unicodedata.normalize("NFKC", text)
    return re.sub(r"\s+", "", text)


def char_ngrams(text: str, n: int) -> set[str]:
    return {text[i:i + n] for i in range(len(text) - n + 1)}


def jaccard(a: set[str], b: set[str]) -> float:
    if not a or not b:
        return 0.0
    return len(a & b) / len(a | b)


def parse_frontmatter(text: str) -> dict[str, Any]:
    match = re.match(r"\A---\s*\n(.*?)\n---\s*\n", text, flags=re.S)
    if not match:
        return {"title": "", "tags": [], "draft": False}
    block = match.group(1)
    title_match = re.search(r"(?m)^title:\s*[\"']?(.*?)[\"']?\s*$", block)
    draft_match = re.search(r"(?m)^draft:\s*(true|false)\s*$", block)
    tags: list[str] = []
    inline_tags = re.search(r"(?m)^tags:\s*\[(.*?)\]\s*$", block)
    if inline_tags:
        tags = [
            item.strip().strip("\"'")
            for item in inline_tags.group(1).split(",")
            if item.strip()
        ]
    in_tags = False
    for line in block.splitlines():
        if re.match(r"^tags:\s*$", line):
            in_tags = True
            continue
        if in_tags:
            item = re.match(r"^\s+-\s*[\"']?(.*?)[\"']?\s*$", line)
            if item:
                tags.append(item.group(1))
            elif line.strip():
                in_tags = False
    return {
        "title": title_match.group(1) if title_match else "",
        "tags": tags,
        "draft": bool(draft_match and draft_match.group(1) == "true"),
    }


def split_body(text: str) -> str:
    match = re.match(r"\A---\s*\n.*?\n---\s*\n(.*)\Z", text, flags=re.S)
    return match.group(1) if match else text


def headings_of(body: str) -> list[str]:
    return [
        line.lstrip("#").strip()
        for line in body.splitlines()
        if line.startswith("## ") or line.startswith("### ")
    ]


def blocks_of(body: str) -> list[str]:
    blocks: list[str] = []
    buf = ""
    for para in [p.strip() for p in re.split(r"\n\s*\n", body) if p.strip()]:
        if para.startswith("#"):
            continue
        buf += para
        if len(buf) >= 400:
            blocks.append(buf)
            buf = ""
    if buf:
        blocks.append(buf)
    return blocks


def theme_terms(title: str, tags: list[str]) -> list[str]:
    core = re.sub(r"[【】『』「」]", " ", title)
    core = core.replace("の違和感", " ").replace("違和感", " ")
    terms: list[str] = []
    for chunk in re.split(r"[、。・：:｜|/／\s　\-—―…？?！!()（）\[\]【】]+", core):
        chunk = chunk.strip()
        if len(chunk) < 2:
            continue
        for part in re.split(r"(?:は|が|を|に|の|へ|と|で|も|や|か)", chunk):
            part = part.strip()
            if len(part) >= 2 and part not in STOP_CHUNKS:
                terms.append(part)
    for tag in tags:
        if tag not in ("世界の違和感", "World Frictions") and len(tag) >= 2:
            terms.append(tag)
    seen: set[str] = set()
    out: list[str] = []
    for term in terms:
        if term not in seen:
            seen.add(term)
            out.append(term)
    return out


def load_corpus(article_dir: Path) -> list[dict[str, Any]]:
    corpus: list[dict[str, Any]] = []
    if not article_dir.exists():
        return corpus
    for path in sorted(article_dir.glob("*.md")):
        text = path.read_text(encoding="utf-8")
        fm = parse_frontmatter(text)
        if fm["draft"]:
            continue
        body = split_body(text)
        norm = normalize(body)
        corpus.append({
            "slug": path.stem,
            "title": fm["title"],
            "tags": fm["tags"],
            "body": body,
            "norm": norm,
            "grams5": char_ngrams(norm, 5),
            "shingles8": char_ngrams(norm, 8),
        })
    return corpus


def _coverage(title: str, tags: list[str], body: str) -> tuple[float, float]:
    terms = [normalize(t) for t in theme_terms(title, tags)]
    blocks = blocks_of(body)
    if not blocks or not terms:
        return 0.0, 0.0
    hits = [any(t in normalize(b) for t in terms) for b in blocks]
    coverage = sum(hits) / len(hits)
    half = len(blocks) // 2
    latter = hits[half:] if half else hits
    latter_coverage = sum(latter) / len(latter) if latter else 0.0
    return coverage, latter_coverage


def evaluate(
    *,
    title: str,
    body: str,
    tags: list[str],
    corpus: list[dict[str, Any]],
    slug: str | None = None,
    en_title: str | None = None,
    en_body: str | None = None,
    en_tags: list[str] | None = None,
    en_corpus: list[dict[str, Any]] | None = None,
) -> dict[str, Any]:
    """Evaluate one candidate article against the published corpus."""
    failures: list[str] = []
    warnings: list[str] = []

    others = [c for c in corpus if c["slug"] != slug]
    norm = normalize(body)
    grams5 = char_ngrams(norm, 5)
    shingles8 = char_ngrams(norm, 8)

    max_sim = 0.0
    max_partner = ""
    for other in others:
        sim = jaccard(grams5, other["grams5"])
        if sim > max_sim:
            max_sim = sim
            max_partner = other["slug"]

    df: Counter[str] = Counter()
    for other in others:
        for shingle in other["shingles8"]:
            df[shingle] += 1
    boilerplate = (
        sum(1 for s in shingles8 if df[s] >= 2) / len(shingles8)
        if shingles8 else 0.0
    )

    coverage, latter_coverage = _coverage(title, tags, body)
    blocked_hits = [h for h in headings_of(body) if h in BLOCKED_HEADINGS_JA]

    if max_sim >= JACCARD_FAIL:
        failures.append(
            f"body similarity {max_sim:.3f} >= {JACCARD_FAIL} "
            f"(closest: {max_partner})"
        )
    elif max_sim >= JACCARD_WARN:
        warnings.append(
            f"body similarity {max_sim:.3f} >= {JACCARD_WARN} "
            f"(closest: {max_partner})"
        )
    if boilerplate >= BOILERPLATE_FAIL:
        failures.append(f"boilerplate ratio {boilerplate:.3f} >= {BOILERPLATE_FAIL}")
    elif boilerplate >= BOILERPLATE_WARN:
        warnings.append(f"boilerplate ratio {boilerplate:.3f} >= {BOILERPLATE_WARN}")
    if coverage < THEME_COVERAGE_FAIL:
        failures.append(f"theme coverage {coverage:.3f} < {THEME_COVERAGE_FAIL}")
    elif coverage < THEME_COVERAGE_WARN:
        warnings.append(f"theme coverage {coverage:.3f} < {THEME_COVERAGE_WARN}")
    if latter_coverage < LATTER_COVERAGE_FAIL:
        failures.append(
            f"latter-half theme coverage {latter_coverage:.3f} < {LATTER_COVERAGE_FAIL}"
        )
    elif latter_coverage < LATTER_COVERAGE_WARN:
        warnings.append(
            f"latter-half theme coverage {latter_coverage:.3f} < {LATTER_COVERAGE_WARN}"
        )
    if len(blocked_hits) >= BLOCKLIST_FAIL_HITS:
        failures.append(
            f"{len(blocked_hits)} blocklisted generic headings: "
            + ", ".join(blocked_hits[:5])
        )
    elif blocked_hits:
        warnings.append(f"blocklisted generic heading: {blocked_hits[0]}")

    metrics: dict[str, Any] = {
        "max_jaccard5": round(max_sim, 4),
        "max_sim_partner": max_partner,
        "boilerplate_ratio": round(boilerplate, 4),
        "theme_coverage": round(coverage, 3),
        "latter_coverage": round(latter_coverage, 3),
        "blocked_headings": blocked_hits,
    }

    if en_body is not None and en_corpus is not None:
        en_others = [c for c in en_corpus if c["slug"] != slug]
        en_grams = char_ngrams(normalize(en_body), 5)
        en_max = 0.0
        en_partner = ""
        for other in en_others:
            sim = jaccard(en_grams, other["grams5"])
            if sim > en_max:
                en_max = sim
                en_partner = other["slug"]
        en_blocked = [h for h in headings_of(en_body) if h in BLOCKED_HEADINGS_EN]
        metrics["en_max_jaccard5"] = round(en_max, 4)
        metrics["en_max_sim_partner"] = en_partner
        metrics["en_blocked_headings"] = en_blocked
        if en_max >= EN_JACCARD_FAIL:
            failures.append(
                f"EN body similarity {en_max:.3f} >= {EN_JACCARD_FAIL} "
                f"(closest: {en_partner})"
            )
        elif en_max >= EN_JACCARD_WARN:
            warnings.append(
                f"EN body similarity {en_max:.3f} >= {EN_JACCARD_WARN} "
                f"(closest: {en_partner})"
            )
        if len(en_blocked) >= BLOCKLIST_FAIL_HITS:
            failures.append(
                f"{len(en_blocked)} blocklisted EN generic headings: "
                + ", ".join(en_blocked[:5])
            )
        elif en_blocked:
            warnings.append(f"blocklisted EN generic heading: {en_blocked[0]}")

    return {
        "passed": not failures,
        "failures": failures,
        "warnings": warnings,
        "metrics": metrics,
    }


def assert_original(**kwargs: Any) -> dict[str, Any]:
    result = evaluate(**kwargs)
    if not result["passed"]:
        raise ValueError(
            "content originality gate failed: " + "; ".join(result["failures"])
        )
    return result


def _verdict(boilerplate: float, coverage: float, latter: float) -> str:
    if boilerplate >= 0.50 or (coverage <= 0.34 and boilerplate >= 0.30):
        return "severe"
    if boilerplate >= 0.25 or (coverage <= 0.50 and boilerplate >= 0.15) or latter <= 0.25:
        return "rewrite"
    return "ok"


def corpus_audit(
    article_dir: Path = DEFAULT_ARTICLE_DIR,
    en_dir: Path = DEFAULT_EN_DIR,
) -> dict[str, Any]:
    corpus = load_corpus(article_dir)
    en_corpus = load_corpus(en_dir)
    en_by_slug = {c["slug"]: c for c in en_corpus}
    rows: list[dict[str, Any]] = []
    for article in corpus:
        en = en_by_slug.get(article["slug"])
        result = evaluate(
            title=article["title"],
            body=article["body"],
            tags=article["tags"],
            corpus=corpus,
            slug=article["slug"],
            en_body=en["body"] if en else None,
            en_corpus=en_corpus if en else None,
        )
        m = result["metrics"]
        rows.append({
            "slug": article["slug"],
            "verdict": _verdict(
                m["boilerplate_ratio"], m["theme_coverage"], m["latter_coverage"]
            ),
            "gate_passed": result["passed"],
            "failures": result["failures"],
            **m,
        })
    counts = Counter(r["verdict"] for r in rows)
    return {
        "articles": len(rows),
        "verdicts": dict(counts),
        "gate_failures": sum(1 for r in rows if not r["gate_passed"]),
        "rows": rows,
    }


def _evaluate_file(
    path: Path,
    en_path: Path | None,
    article_dir: Path,
    en_dir: Path,
) -> dict[str, Any]:
    text = path.read_text(encoding="utf-8")
    fm = parse_frontmatter(text)
    en_body = None
    en_title = None
    en_tags = None
    if en_path is not None and en_path.exists():
        en_text = en_path.read_text(encoding="utf-8")
        en_fm = parse_frontmatter(en_text)
        en_body = split_body(en_text)
        en_title = en_fm["title"]
        en_tags = en_fm["tags"]
    result = evaluate(
        title=fm["title"],
        body=split_body(text),
        tags=fm["tags"],
        corpus=load_corpus(article_dir),
        slug=path.stem,
        en_title=en_title,
        en_body=en_body,
        en_tags=en_tags,
        en_corpus=load_corpus(en_dir) if en_body is not None else None,
    )
    result["slug"] = path.stem
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="*", type=Path, help="candidate article .md files")
    parser.add_argument("--en-file", type=Path, default=None,
                        help="EN mirror for a single candidate file")
    parser.add_argument("--article-dir", type=Path, default=DEFAULT_ARTICLE_DIR)
    parser.add_argument("--en-dir", type=Path, default=DEFAULT_EN_DIR)
    parser.add_argument("--json", action="store_true", help="print JSON results")
    parser.add_argument("--corpus-audit", action="store_true",
                        help="audit the whole corpus instead of candidate files")
    parser.add_argument("--report", type=Path, default=None,
                        help="write corpus audit JSON report to this path")
    parser.add_argument("--strict", action="store_true",
                        help="corpus audit exits 1 when severe articles exist")
    args = parser.parse_args()

    if args.corpus_audit:
        report = corpus_audit(args.article_dir, args.en_dir)
        summary = {k: report[k] for k in ("articles", "verdicts", "gate_failures")}
        print(json.dumps(summary, ensure_ascii=False, indent=2))
        severe = [r["slug"] for r in report["rows"] if r["verdict"] == "severe"]
        if severe:
            print(f"severe ({len(severe)}): " + ", ".join(severe[:20])
                  + (" ..." if len(severe) > 20 else ""))
        if args.report:
            args.report.parent.mkdir(parents=True, exist_ok=True)
            args.report.write_text(
                json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8"
            )
            print(f"report written: {args.report}")
        if args.strict and severe:
            return 1
        return 0

    if not args.files:
        parser.error("candidate files are required unless --corpus-audit is used")

    all_passed = True
    results = []
    for path in args.files:
        en_path = args.en_file
        if en_path is None:
            candidate_en = args.en_dir / path.name
            en_path = candidate_en if candidate_en.exists() else None
        result = _evaluate_file(path, en_path, args.article_dir, args.en_dir)
        results.append(result)
        if not result["passed"]:
            all_passed = False
        if not args.json:
            status = "PASS" if result["passed"] else "FAIL"
            m = result["metrics"]
            print(
                f"[{status}] {result['slug']}: jaccard={m['max_jaccard5']:.3f} "
                f"({m['max_sim_partner']}) boilerplate={m['boilerplate_ratio']:.3f} "
                f"theme={m['theme_coverage']:.3f} latter={m['latter_coverage']:.3f}"
            )
            for failure in result["failures"]:
                print(f"  FAIL: {failure}")
            for warning in result["warnings"]:
                print(f"  WARN: {warning}")
    if args.json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
    return 0 if all_passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
