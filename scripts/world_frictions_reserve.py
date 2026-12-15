#!/usr/bin/env python3
"""World Frictions reserve: preselected topics used as LLM briefs.

Reserve specs hold evergreen editorial framing (topic / tension / question /
practice / lens) and a preselected source set. They are NOT deterministic
article templates: the fixed 10-section template that previously turned every
spec into a near-duplicate article was abolished on 2026-12-15 after a corpus
audit found 12 template-generated articles sharing 74-87% of their body text.

Publication from a spec now requires the same path as a fresh article:
LLM writing from the brief, the deterministic candidate gate (including the
content originality gate), and the independent review gate. When no provider
is available, generation fails, or a gate rejects the draft, the run publishes
nothing for that day instead of falling back to template text.

Specs with "held": true are frozen: they stay in the inventory as briefs for
future editorial review but are never materialized. The six specs that were
unused at audit time are held; unholding one requires a human spec review.
"""
from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any

import generate_world_frictions as core

ROOT = Path(__file__).resolve().parents[1]
RESERVE_DIR = ROOT / "fallback" / "world-frictions"
WARNING_THRESHOLD = 5
CRITICAL_THRESHOLD = 2

REQUIRED_FIELDS = {
    "slug", "title", "social_title", "description", "summary", "tags",
    "title_en", "social_title_en", "description_en", "summary_en", "tags_en",
    "topic", "tension", "question", "practice", "lens",
    "topic_en", "tension_en", "question_en", "practice_en", "lens_en", "sources",
}


def _spec_paths() -> list[Path]:
    return sorted(RESERVE_DIR.glob("*.json"))


def _load(path: Path) -> dict[str, Any]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError(f"{path.name}: reserve must be an object")
    return data


def _sources(spec: dict[str, Any]) -> list[dict[str, str]]:
    return [
        {
            "title": str(item["title"]).strip(),
            "url": str(item["url"]).strip(),
            "kind": str(item["kind"]).strip(),
        }
        for item in spec["sources"]
    ]


def is_held(spec: dict[str, Any]) -> bool:
    return spec.get("held") is True


def build_brief(spec: dict[str, Any], sources: list[dict[str, str]]) -> dict[str, Any]:
    """Turn a reserve spec into a writer brief (discovery output shape)."""
    return {
        "publish": True,
        "slug": spec["slug"],
        "selection_reason": "reserve brief selected after fresh-path unavailability",
        "thesis": spec["tension"],
        "angle": spec["lens"],
        "editorial_framing": {
            "topic": spec["topic"],
            "tension": spec["tension"],
            "question": spec["question"],
            "practice": spec["practice"],
            "lens": spec["lens"],
            "topic_en": spec["topic_en"],
            "tension_en": spec["tension_en"],
            "question_en": spec["question_en"],
            "practice_en": spec["practice_en"],
            "lens_en": spec["lens_en"],
            "title_hint": spec["title"],
            "title_hint_en": spec["title_en"],
        },
        "verified_facts": [],
        "sources": sources,
        "originality_constraints": (
            "Never reuse any sentence (20+ characters) from a published "
            "article, in Japanese or English; mark primary-source "
            "quotations as quotations with their source. Compare the topic "
            "and angle against existing_article_titles before writing; if "
            "the central question overlaps an existing article, reframe to "
            "a clearly different question."
        ),
        "existing_article_titles": [],
    }


def validate_spec(
    spec: dict[str, Any], *, check_duplicate: bool = True
) -> tuple[dict[str, Any], list[dict[str, str]]]:
    """Static brief contract: fields, sources, and slug/title duplication.

    Body-level quality (including originality) is enforced later by
    core.validate_candidate on the LLM-written candidate, not here.
    """
    missing = sorted(REQUIRED_FIELDS - set(spec))
    if missing:
        raise ValueError("missing reserve fields: " + ", ".join(missing))
    for field in ("topic", "tension", "question", "practice", "lens"):
        if not str(spec[field]).strip():
            raise ValueError(f"reserve brief field is empty: {field}")
    sources, _ = core.validate_sources(_sources(spec), set())
    existing: list[dict[str, Any]] = []
    if check_duplicate:
        probe = {"slug": spec["slug"], "canonical": {"title": spec["title"]}}
        existing = core.existing_world_frictions()
        core.check_duplicate(probe, existing, sources)
    brief = build_brief(spec, sources)
    brief["existing_article_titles"] = [
        str(entry.get("title") or entry.get("slug") or "") for entry in existing
    ]
    return brief, sources


def _instructions() -> str:
    base = core.PROMPT_PATH.read_text(encoding="utf-8")
    return base + (
        "\n\nAUTOMATION ADDENDUM\n"
        "You are running without human editorial approval. Publish by default "
        "when hard factual, source, duplication, originality, legal-risk and "
        "structural checks pass. Do not block publication for subjective score "
        "or polish alone."
    )


def generate_candidate_from_spec(spec: dict[str, Any]) -> tuple[dict[str, Any], list[dict[str, str]]]:
    """Write, gate, and independently review one candidate from a spec brief."""
    brief, sources = validate_spec(spec, check_duplicate=True)
    model = os.getenv("WORLD_FRICTIONS_MODEL") or core.DEFAULT_MODEL
    instructions = _instructions()

    written, _writer_payload = core.call_openai(
        model=model,
        instructions=instructions,
        input_text=core.writer_prompt({**brief, "sources": sources}),
        max_output_tokens=6000,
        web_search=False,
    )
    canonical = written.get("canonical")
    english = written.get("english_canonical")
    if not isinstance(canonical, dict) or not isinstance(english, dict):
        raise RuntimeError("Writer response must contain canonical and english_canonical")
    derivatives, _derivative_payload = core.call_openai(
        model=model,
        instructions=instructions,
        input_text=core.derivative_prompt(canonical, english, sources),
        max_output_tokens=5200,
        web_search=False,
    )
    candidate = {
        **brief,
        "canonical": {**canonical, "sources": sources},
        "english_canonical": {**english, "sources": sources},
        **derivatives,
    }
    existing = core.existing_world_frictions()
    sources, _matched = core.validate_candidate(candidate, existing=existing, retrieved=set())

    reviewer_instructions = (
        "You are the independent review desk for HDN's World Frictions editorial series. "
        "Your role is to prevent automated publication of weak, misleading, repetitive, defamatory, or poorly sourced work. "
        "Be conservative and return JSON only."
    )
    review, _review_payload = core.call_openai(
        model=model,
        instructions=reviewer_instructions,
        input_text=core.review_prompt(candidate, existing),
        max_output_tokens=4000,
        web_search=True,
    )
    core.validate_review(review)
    return candidate, sources


def unused_specs() -> list[tuple[Path, dict[str, Any]]]:
    rows = []
    for path in _spec_paths():
        spec = _load(path)
        if (core.ARTICLE_DIR / f"{spec.get('slug','')}.md").exists():
            continue
        rows.append((path, spec))
    return rows


def publishable_specs() -> list[tuple[Path, dict[str, Any]]]:
    return [(path, spec) for path, spec in unused_specs() if not is_held(spec)]


def reserve_health(remaining: int) -> str:
    if remaining <= CRITICAL_THRESHOLD:
        return "critical"
    if remaining <= WARNING_THRESHOLD:
        return "warning"
    return "healthy"


def materialize_reserve(provider_reason: str) -> dict[str, Any]:
    """Try each publishable spec through the LLM brief path.

    Returns a result dict. When nothing can be published (all specs held,
    providers down, or gates rejecting every draft) the run skips cleanly
    with publish=false instead of emitting template text.
    """
    errors: list[str] = []
    unused = unused_specs()
    publishable = [(path, spec) for path, spec in unused if not is_held(spec)]
    held_count = len(unused) - len(publishable)

    for path, spec in publishable:
        try:
            candidate, sources = generate_candidate_from_spec(spec)
            canonical_url, _written = core.write_bundle(candidate, sources)
            remaining = len(unused_specs())
            result = {
                "publish": True,
                "slug": spec["slug"],
                "title": str(candidate["canonical"]["title"]).strip(),
                "canonical_url": canonical_url,
                "reason": "llm_brief_reserve_after_provider_failure",
                "reserve_remaining": remaining,
                "reserve_health": reserve_health(remaining),
                "provider_failure": provider_reason,
            }
            core.write_github_output(**result)
            core.write_summary([
                "## World Frictions reserve brief published",
                "",
                f"- Slug: {spec['slug']}",
                f"- Provider trigger: {provider_reason}",
                f"- Reserve remaining: {remaining}",
                f"- Reserve health: {reserve_health(remaining)}",
            ])
            print(json.dumps(result, ensure_ascii=False))
            return result
        except Exception as exc:
            errors.append(f"{path.name}: {exc}")

    remaining = len(unused_specs())
    if not publishable and held_count:
        reason = "world_frictions_reserve_held"
    elif not publishable:
        reason = "world_frictions_reserve_exhausted"
    else:
        reason = "world_frictions_reserve_unavailable"
    result = {
        "publish": False,
        "reason": reason,
        "reserve_remaining": remaining,
        "reserve_health": reserve_health(remaining),
        "reserve_held": held_count,
        "provider_failure": provider_reason,
        "errors": errors,
    }
    core.write_github_output(
        publish="false",
        reason=reason,
        reserve_remaining=remaining,
        reserve_health=reserve_health(remaining),
    )
    core.write_summary([
        "## World Frictions reserve skipped",
        "",
        "No article was published from the reserve.",
        "",
        f"- Reason: {reason}",
        f"- Provider trigger: {provider_reason}",
        f"- Reserve remaining: {remaining} (held: {held_count})",
        *[f"- {error}" for error in errors],
    ])
    print(json.dumps(result, ensure_ascii=False))
    return result


def main() -> int:
    rows = unused_specs()
    held = [(path, spec) for path, spec in rows if is_held(spec)]
    for path, spec in rows:
        validate_spec(spec, check_duplicate=False)
        print(f"{path.name}{' (held)' if is_held(spec) else ''}")
    print(json.dumps({
        "reserve_total": len(_spec_paths()),
        "reserve_unused": len(rows),
        "reserve_held": len(held),
        "reserve_publishable": len(rows) - len(held),
        "reserve_health": reserve_health(len(rows)),
    }))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
