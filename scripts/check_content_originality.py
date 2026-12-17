#!/usr/bin/env python3
"""Content originality gate for HDN Articles.

Blocks publication of template-generated near-duplicate articles and of any
reuse of existing text or topics (user directive 2026-12-15: reusing the
same sentences or the same topic/angle is strictly forbidden). The method
mirrors the 2026-12-15 corpus audit (see the audit report for calibration):

- character 5-gram Jaccard similarity against every published article
- boilerplate ratio: share of character 8-grams shared with >=2 other articles
- sentence-level reuse: one verbatim sentence of >=20 characters shared with
  a published article blocks publication (sentences visibly marked as
  quotations only warn; site-standard notices such as legal disclaimers and
  source-attribution lines are excluded)
- topic duplication: token similarity of title + theme terms against every
  published article; >=0.50 blocks a new article whose angle is not
  differentiated
- theme coverage: share of ~400-char body blocks that mention a theme term
  derived from the title/tags (overall and latter half)
- generic-heading blocklist (template headings identified by the audit)
- English mirror: Jaccard + sentence reuse against the EN corpus + EN
  heading blocklist
- social derivatives (corpus audit only): verbatim content sentences of
  >=20 characters shared between social/<slug>/*.md files are reported
  with counts and file pairs, and fail the audit under --strict
  (structural lines such as title lines, link labels, URL-only lines and
  hashtag-only lines are excluded)

Thresholds are calibrated on the audited corpus, whose distribution is
bimodal: legitimate articles stay at Jaccard <= 0.09 / boilerplate <= 0.19 /
topic similarity <= 0.30, while template articles sit at Jaccard >= 0.64 /
boilerplate >= 0.74 / topic similarity up to 0.67. Sentence-level sharing
among legitimate articles is limited to standard notices and one stock
sentence reused by seven LHub articles; pre-existing sharing in an
unchanged published article warns instead of failing, so the strict rules
bind new and rewritten text without retroactively blocking untouched
articles.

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
DEFAULT_SOCIAL_DIR = ROOT / "social"

# Social derivative copy (social/<slug>/*.md) is distribution text, not
# article prose, but the no-reuse directive covers it too: the 2026-12-16
# social audit found template sentences shared across up to 76 slugs
# because derivatives were treated as link-only text and never checked.
# The corpus audit therefore also scans social files for verbatim content
# sentences (>=20 normalized characters) shared between different files.
# Structural lines are excluded: title lines, link labels, URL-only lines,
# hashtag-only lines, and the bilingual separator.
SOCIAL_STRUCTURAL_LINES = {
    "English follows below.",
    "Read the full article:",
    "続きはこちら",
    "記事はこちら",
    "詳しくはこちら",
}

# Fail thresholds (publication blocked). Warn bands surface quality targets
# without blocking: boilerplate < 0.25, theme coverage >= 0.75. Tightened
# 2026-12-15 (Jaccard/boilerplate fail 0.30 -> 0.20) per the user's
# no-reuse directive; legitimate corpus maxima are 0.09 / 0.19.
JACCARD_FAIL = 0.20
JACCARD_WARN = 0.12
BOILERPLATE_FAIL = 0.20
BOILERPLATE_WARN = 0.15
THEME_COVERAGE_FAIL = 0.50
THEME_COVERAGE_WARN = 0.75
LATTER_COVERAGE_FAIL = 0.25
LATTER_COVERAGE_WARN = 0.50
EN_JACCARD_FAIL = 0.20
EN_JACCARD_WARN = 0.12
# Sentence-level reuse: a single shared sentence of >=20 normalized
# characters blocks publication (quotations marked as such only warn).
SENTENCE_MIN_CHARS = 20
SENTENCE_MIN_WORD_CHARS = 10
# Topic duplication: title+theme token Jaccard. Legitimate corpus maximum
# is 0.294; template reserve articles reach 0.667.
TOPIC_SIMILARITY_FAIL = 0.50
TOPIC_SIMILARITY_WARN = 0.35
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


def topic_tokens(title: str, tags: list[str]) -> set[str]:
    return {normalize(t) for t in theme_terms(title, tags)}


# Site-standard notices (legal disclaimers, source-attribution lines) are
# repeated verbatim by design; they are not article prose reuse and are
# excluded from the sentence-level check (counted separately in audits).
STANDARD_NOTICE_PATTERNS = [
    re.compile(r"個別の(診療|医療|法務|広告)判断は"),
    re.compile(r"この記事は.*公開情報をもとに.*整理したものです"),
    re.compile(r"専門家に(ご)?相談ください"),
    re.compile(r"This article is an HDN practical interpretation"),
    re.compile(r"does not constitute (medical|legal|financial) advice", re.I),
    re.compile(r"for informational purposes only", re.I),
]

_QUOTE_BRACKETS = "「」『』“”"


def _strip_markdown(text: str) -> str:
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"https?://\S+", "", text)
    return re.sub(r"[*_`~]", "", text)


def _sentence_norm(text: str) -> str:
    norm = normalize(_strip_markdown(text))
    return norm.translate({ord(c): None for c in _QUOTE_BRACKETS})


def _is_notice(norm: str) -> bool:
    return any(pattern.search(norm) for pattern in STANDARD_NOTICE_PATTERNS)


def sentences_of(body: str) -> list[dict[str, Any]]:
    """Extract comparable sentences with quotation/notice flags.

    A sentence counts when it has >=20 normalized characters, >=10 word
    characters, and either ends with sentence punctuation or is >=40
    characters (headings, link fragments and citation-list entries are
    excluded). Sentences inside 「」『』“” spans or blockquote lines are
    flagged as quotations. Source/reference sections are excluded: citing
    the same source in the same format is not prose reuse.
    """
    out: list[dict[str, Any]] = []
    # Split into heading-delimited blocks so source sections can be skipped.
    blocks: list[tuple[str, str]] = []
    heading = ""
    buf: list[str] = []
    for line in body.splitlines():
        if line.startswith("## ") or line.startswith("### "):
            blocks.append((heading, "\n".join(buf)))
            heading = line.lstrip("#").strip()
            buf = []
        else:
            buf.append(line)
    blocks.append((heading, "\n".join(buf)))

    for heading, block in blocks:
        if re.search(r"(出典|参考|一次資料|Sources?|References)", heading):
            continue
        for para in re.split(r"\n\s*\n", block):
            spans = [
                _sentence_norm(m.group(0))
                for m in re.finditer(r"「[^」]*」|『[^』]*』|“[^”]*”|\"[^\"]*\"", para)
            ]
            para_has_citation = "（出典" in para or "(出典" in para
            for raw_line in para.splitlines():
                line = raw_line.strip()
                if not line or line.startswith("#"):
                    continue
                quote_line = line.startswith(">")
                if quote_line:
                    line = line.lstrip(">").strip()
                if re.match(r"^(出典|参考情報?|Sources?|References)\s*[:：]", line):
                    continue
                if re.match(r"^[-*+]\s", line) and "http" in line:
                    continue  # source-list entry, not prose
                text = _strip_markdown(line)
                for part in re.split(r"(?<=[。！？])|(?<=[.!?])\s+", text):
                    norm = _sentence_norm(part)
                    if len(norm) < SENTENCE_MIN_CHARS:
                        continue
                    if sum(1 for ch in norm if ch.isalnum()) < SENTENCE_MIN_WORD_CHARS:
                        continue
                    ends_sentence = norm.endswith(("。", "！", "？", ".", "!", "?"))
                    if not ends_sentence and len(norm) < 40:
                        continue
                    quoted = quote_line or any(
                        span and (norm in span or span in norm) for span in spans
                    ) or (para_has_citation and bool(spans))
                    out.append({
                        "norm": norm,
                        "quoted": bool(quoted),
                        "notice": _is_notice(norm),
                    })
    return out


def social_sentences_of(text: str) -> list[str]:
    """Extract comparable content sentences from one social derivative file.

    The first non-empty line is the title line and is excluded, as are
    structural label lines, URL-only lines and hashtag-only lines.
    Markdown heading markers and list bullets are stripped; the remaining
    text is split into sentences and normalized like article sentences.
    """
    out: list[str] = []
    title_seen = False
    for raw_line in text.splitlines():
        line = raw_line.strip()
        if not line:
            continue
        if not title_seen:
            title_seen = True
            if line.startswith("【"):
                continue
        if line.rstrip("：:") in SOCIAL_STRUCTURAL_LINES or line in SOCIAL_STRUCTURAL_LINES:
            continue
        if re.fullmatch(r"https?://\S+", line):
            continue
        tokens = line.split()
        if tokens and all(token.startswith("#") for token in tokens):
            continue
        line = line.lstrip("#").strip()
        line = re.sub(r"^(?:[-*+]|\d+\.)\s+", "", line)
        text_part = _strip_markdown(line)
        for part in re.split(r"(?<=[。！？])|(?<=[.!?])\s+", text_part):
            norm = _sentence_norm(part)
            if len(norm) < SENTENCE_MIN_CHARS:
                continue
            if sum(1 for ch in norm if ch.isalnum()) < SENTENCE_MIN_WORD_CHARS:
                continue
            out.append(norm)
    return out


def social_audit(social_dir: Path = DEFAULT_SOCIAL_DIR) -> dict[str, Any]:
    """Detect verbatim content sentences shared across social files.

    Returns the number of distinct shared sentences, the file pairs that
    share at least one, and a per-sentence listing (preview + files) so a
    weekly audit can point at exactly what to rewrite. A sentence repeated
    inside one file only is not cross-file reuse and is not reported.
    """
    sentence_files: dict[str, set[str]] = {}
    files_checked = 0
    slugs_checked: set[str] = set()
    if social_dir.exists():
        for slug_dir in sorted(p for p in social_dir.iterdir() if p.is_dir()):
            for path in sorted(slug_dir.glob("*.md")):
                files_checked += 1
                slugs_checked.add(slug_dir.name)
                rel = f"{slug_dir.name}/{path.name}"
                for norm in set(social_sentences_of(path.read_text(encoding="utf-8"))):
                    sentence_files.setdefault(norm, set()).add(rel)
    shared = {norm: files for norm, files in sentence_files.items() if len(files) >= 2}
    pairs: set[tuple[str, str]] = set()
    for files in shared.values():
        ordered = sorted(files)
        for i in range(len(ordered)):
            for j in range(i + 1, len(ordered)):
                pairs.add((ordered[i], ordered[j]))
    shared_list = [
        {"sentence": norm[:80], "files": sorted(files)}
        for norm, files in sorted(shared.items(), key=lambda item: -len(item[1]))
    ]
    return {
        "files_checked": files_checked,
        "slugs_checked": len(slugs_checked),
        "shared_sentence_count": len(shared),
        "shared_pair_count": len(pairs),
        "shared_pairs": [list(pair) for pair in sorted(pairs)],
        "shared_sentences": shared_list,
    }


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
            "sentences": sentences_of(body),
            "topic_tokens": topic_tokens(fm["title"], fm["tags"]),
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

    # Pre-existing state: an unchanged published article (same slug, same
    # body) introduces no new duplication, so sentence/topic findings warn
    # instead of failing. New articles and rewrites (changed body) get the
    # full strict rules. Topic findings also warn when the title is
    # unchanged, because rewrites keep titles by policy.
    existing_entry = (
        next((c for c in corpus if c["slug"] == slug), None) if slug else None
    )
    unchanged = bool(existing_entry and existing_entry["norm"] == norm)
    title_unchanged = bool(existing_entry and existing_entry["title"] == title)

    # Sentence-level reuse: one shared sentence of >=20 chars blocks.
    sentence_partners: dict[str, set[str]] = {}
    for other in others:
        for sent in other.get("sentences", []):
            if not sent["notice"]:
                sentence_partners.setdefault(sent["norm"], set()).add(other["slug"])
    shared_sentences: list[tuple[str, list[str]]] = []
    quoted_shared: list[tuple[str, list[str]]] = []
    notice_count = 0
    for sent in sentences_of(body):
        if sent["notice"]:
            notice_count += 1
            continue
        partners = sentence_partners.get(sent["norm"])
        if not partners:
            continue
        target = quoted_shared if sent["quoted"] else shared_sentences
        target.append((sent["norm"], sorted(partners)))
    if shared_sentences:
        examples = "; ".join(
            f"\"{text[:40]}...\" ({', '.join(partners[:3])})"
            for text, partners in shared_sentences[:3]
        )
        message = (
            f"{len(shared_sentences)} sentence(s) reused verbatim from "
            f"published articles: {examples}"
        )
        if unchanged:
            warnings.append(
                "pre-existing " + message
                + " — rephrase when this article is next revised"
            )
        else:
            failures.append(message)
    if quoted_shared:
        warnings.append(
            f"{len(quoted_shared)} quoted sentence(s) also appear in "
            "published articles (marked as quotation)"
        )

    # Topic duplication: title + theme tokens vs published articles.
    candidate_tokens = topic_tokens(title, tags)
    topic_max = 0.0
    topic_partner = ""
    for other in others:
        sim = jaccard(candidate_tokens, other.get("topic_tokens", set()))
        if sim > topic_max:
            topic_max = sim
            topic_partner = other["slug"]
    if topic_max >= TOPIC_SIMILARITY_FAIL:
        message = (
            f"topic similarity {topic_max:.3f} >= {TOPIC_SIMILARITY_FAIL} "
            f"(closest: {topic_partner}); differentiate the angle or drop the topic"
        )
        if title_unchanged or unchanged:
            warnings.append("pre-existing " + message)
        else:
            failures.append(message)
    elif topic_max >= TOPIC_SIMILARITY_WARN:
        warnings.append(
            f"topic similarity {topic_max:.3f} >= {TOPIC_SIMILARITY_WARN} "
            f"(closest: {topic_partner})"
        )

    metrics: dict[str, Any] = {
        "max_jaccard5": round(max_sim, 4),
        "max_sim_partner": max_partner,
        "boilerplate_ratio": round(boilerplate, 4),
        "theme_coverage": round(coverage, 3),
        "latter_coverage": round(latter_coverage, 3),
        "blocked_headings": blocked_hits,
        "shared_sentence_count": len(shared_sentences),
        "shared_sentence_partners": sorted(
            {p for _text, partners in shared_sentences for p in partners}
        )[:10],
        "quoted_shared_sentence_count": len(quoted_shared),
        "standard_notice_count": notice_count,
        "topic_max_similarity": round(topic_max, 3),
        "topic_max_partner": topic_partner,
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

        # EN sentence-level reuse, same rules as JA.
        en_norm = normalize(en_body)
        en_existing = (
            next((c for c in en_corpus if c["slug"] == slug), None) if slug else None
        )
        en_unchanged = bool(en_existing and en_existing["norm"] == en_norm)
        en_sentence_partners: dict[str, set[str]] = {}
        for other in en_others:
            for sent in other.get("sentences", []):
                if not sent["notice"]:
                    en_sentence_partners.setdefault(sent["norm"], set()).add(other["slug"])
        en_shared: list[tuple[str, list[str]]] = []
        en_quoted_shared = 0
        for sent in sentences_of(en_body):
            if sent["notice"]:
                continue
            partners = en_sentence_partners.get(sent["norm"])
            if not partners:
                continue
            if sent["quoted"]:
                en_quoted_shared += 1
            else:
                en_shared.append((sent["norm"], sorted(partners)))
        metrics["en_shared_sentence_count"] = len(en_shared)
        metrics["en_shared_sentence_partners"] = sorted(
            {p for _text, partners in en_shared for p in partners}
        )[:10]
        metrics["en_quoted_shared_sentence_count"] = en_quoted_shared
        if en_shared:
            examples = "; ".join(
                f"\"{text[:40]}...\" ({', '.join(partners[:3])})"
                for text, partners in en_shared[:3]
            )
            message = (
                f"{len(en_shared)} EN sentence(s) reused verbatim from "
                f"published articles: {examples}"
            )
            if en_unchanged:
                warnings.append(
                    "pre-existing " + message
                    + " — rephrase when this article is next revised"
                )
            else:
                failures.append(message)
        if en_quoted_shared:
            warnings.append(
                f"{en_quoted_shared} quoted EN sentence(s) also appear in "
                "published articles (marked as quotation)"
            )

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
    social_dir: Path = DEFAULT_SOCIAL_DIR,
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
            "warnings": result["warnings"],
            **m,
        })
    counts = Counter(r["verdict"] for r in rows)

    # Pair-level duplication statistics for the weekly audit: how many
    # article pairs share at least one verbatim sentence, and which pairs
    # duplicate a topic at fail-level similarity.
    sentence_map: dict[str, set[str]] = {}
    for article in corpus:
        for sent in article["sentences"]:
            if not sent["notice"]:
                sentence_map.setdefault(sent["norm"], set()).add(article["slug"])
    sentence_pairs: set[tuple[str, str]] = set()
    for slugs in sentence_map.values():
        ordered = sorted(slugs)
        for i in range(len(ordered)):
            for j in range(i + 1, len(ordered)):
                sentence_pairs.add((ordered[i], ordered[j]))
    topic_pairs: list[dict[str, Any]] = []
    for i, first in enumerate(corpus):
        for second in corpus[i + 1:]:
            sim = jaccard(first["topic_tokens"], second["topic_tokens"])
            if sim >= TOPIC_SIMILARITY_FAIL:
                topic_pairs.append({
                    "a": first["slug"],
                    "b": second["slug"],
                    "similarity": round(sim, 3),
                })
    topic_pairs.sort(key=lambda pair: -pair["similarity"])

    return {
        "articles": len(rows),
        "verdicts": dict(counts),
        "gate_failures": sum(1 for r in rows if not r["gate_passed"]),
        "sentence_duplication_pairs": len(sentence_pairs),
        "articles_with_shared_sentences": sum(
            1 for r in rows if r.get("shared_sentence_count", 0) > 0
        ),
        "topic_duplication_pairs": topic_pairs,
        "social": social_audit(social_dir),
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
    parser.add_argument("--social-dir", type=Path, default=DEFAULT_SOCIAL_DIR,
                        help="social derivative directory scanned by --corpus-audit")
    parser.add_argument("--json", action="store_true", help="print JSON results")
    parser.add_argument("--corpus-audit", action="store_true",
                        help="audit the whole corpus instead of candidate files")
    parser.add_argument("--report", type=Path, default=None,
                        help="write corpus audit JSON report to this path")
    parser.add_argument("--strict", action="store_true",
                        help="corpus audit exits 1 when severe articles or shared social sentences exist")
    args = parser.parse_args()

    if args.corpus_audit:
        report = corpus_audit(args.article_dir, args.en_dir, args.social_dir)
        summary = {k: report[k] for k in ("articles", "verdicts", "gate_failures")}
        summary["sentence_duplication_pairs"] = report["sentence_duplication_pairs"]
        summary["articles_with_shared_sentences"] = report["articles_with_shared_sentences"]
        summary["topic_duplication_pairs"] = len(report["topic_duplication_pairs"])
        social = report["social"]
        summary["social_shared_sentences"] = social["shared_sentence_count"]
        summary["social_shared_pairs"] = social["shared_pair_count"]
        print(json.dumps(summary, ensure_ascii=False, indent=2))
        severe = [r["slug"] for r in report["rows"] if r["verdict"] == "severe"]
        if severe:
            print(f"severe ({len(severe)}): " + ", ".join(severe[:20])
                  + (" ..." if len(severe) > 20 else ""))
        for pair in report["topic_duplication_pairs"][:10]:
            print(
                f"topic duplication {pair['similarity']:.3f}: "
                f"{pair['a']} x {pair['b']}"
            )
        if social["shared_sentence_count"]:
            print(
                f"social shared sentences: {social['shared_sentence_count']} "
                f"across {social['shared_pair_count']} file pairs "
                f"({social['files_checked']} files, {social['slugs_checked']} slugs)"
            )
            for entry in social["shared_sentences"][:10]:
                print(f"  social reuse in {', '.join(entry['files'][:4])}: {entry['sentence']}")
        if args.report:
            args.report.parent.mkdir(parents=True, exist_ok=True)
            args.report.write_text(
                json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8"
            )
            print(f"report written: {args.report}")
        if args.strict and (severe or social["shared_sentence_count"]):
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
                f"theme={m['theme_coverage']:.3f} latter={m['latter_coverage']:.3f} "
                f"shared_sentences={m['shared_sentence_count']} "
                f"topic={m['topic_max_similarity']:.3f} ({m['topic_max_partner']})"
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
