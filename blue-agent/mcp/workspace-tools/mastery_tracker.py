#!/usr/bin/env python3
"""
Deterministic Engineering Mastery (Spaced Repetition) and Task Debt Auditor.
Enforces 3-Tier Attribution rules (only Tier 3 Solo-Authored spaced repetitions
advance to durable_mastery) and extracts active Task Debt from PROGRESS_TRACKER.md.
"""

from __future__ import annotations

import re
import sqlite3
from contextlib import closing
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Optional

SPACING_INTERVALS_DAYS = (1, 3, 7, 21)
VALID_TIERS = {1, 2, 3}
TEMPLATE_SECTION_HEADER = "## 🧩 نظام التخطيط اليومي الموحد"


def _utc_now(now_iso: Optional[str] = None) -> datetime:
    """Parse an optional ISO-8601 timestamp or return current UTC time."""
    if not now_iso:
        return datetime.now(timezone.utc)
    normalized = now_iso.replace("Z", "+00:00")
    parsed = datetime.fromisoformat(normalized)
    if parsed.tzinfo is None:
        return parsed.replace(tzinfo=timezone.utc)
    return parsed.astimezone(timezone.utc)


def init_mastery_db(db_path: Path) -> None:
    """Create mastery tracking tables if they do not exist."""
    db_path.parent.mkdir(parents=True, exist_ok=True)
    with closing(sqlite3.connect(db_path)) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS concepts (
                slug TEXT PRIMARY KEY,
                title TEXT NOT NULL,
                domain TEXT NOT NULL,
                tier INTEGER NOT NULL,
                status TEXT NOT NULL,
                streak INTEGER NOT NULL DEFAULT 0,
                last_score INTEGER NOT NULL DEFAULT 0,
                notes TEXT NOT NULL DEFAULT '',
                last_practiced_at TEXT NOT NULL,
                next_review_at TEXT NOT NULL
            )
            """
        )
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS review_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                slug TEXT NOT NULL,
                tier INTEGER NOT NULL,
                score INTEGER NOT NULL,
                notes TEXT NOT NULL DEFAULT '',
                reviewed_at TEXT NOT NULL
            )
            """
        )
        conn.commit()


def _compute_progression(
    prev_streak: int, tier: int, score: int
) -> tuple[str, int, int]:
    """Compute (status, new_streak, interval_days) under strict 3-Tier pedagogy."""
    if tier < 3 or score < 70:
        return ("working_memory", 0, 1)

    new_streak = prev_streak + 1
    interval_idx = min(new_streak - 1, len(SPACING_INTERVALS_DAYS) - 1)
    interval_days = SPACING_INTERVALS_DAYS[interval_idx]

    if new_streak >= 3 and score >= 80:
        return ("durable_mastery", new_streak, interval_days)
    return ("scheduled_review", new_streak, interval_days)


def log_concept_mastery(
    db_path: Path,
    slug: str,
    title: str,
    domain: str,
    tier: int,
    score: int,
    notes: str = "",
    now_iso: Optional[str] = None,
) -> str:
    """Record a study or coding attempt and compute next spaced-repetition review."""
    clean_slug = re.sub(r"[^a-zA-Z0-9_-]+", "-", slug.strip().lower()).strip("-")
    if not clean_slug:
        raise ValueError("slug must contain alphanumeric characters.")
    if not title.strip():
        raise ValueError("title must not be empty.")
    if tier not in VALID_TIERS:
        raise ValueError("tier must be 1 (AI-Generated), 2 (AI-Audited), or 3 (Solo-Authored).")
    if not (0 <= score <= 100):
        raise ValueError("score must be between 0 and 100.")

    init_mastery_db(db_path)
    now = _utc_now(now_iso)

    with closing(sqlite3.connect(db_path)) as conn:
        row = conn.execute("SELECT streak FROM concepts WHERE slug = ?", (clean_slug,)).fetchone()
        prev_streak = int(row[0]) if row else 0

        status, new_streak, interval_days = _compute_progression(prev_streak, tier, score)
        next_review = now + timedelta(days=interval_days)
        now_str = now.isoformat()
        next_str = next_review.isoformat()

        conn.execute(
            """
            INSERT INTO concepts (slug, title, domain, tier, status, streak, last_score, notes, last_practiced_at, next_review_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(slug) DO UPDATE SET
                title = excluded.title,
                domain = excluded.domain,
                tier = excluded.tier,
                status = excluded.status,
                streak = excluded.streak,
                last_score = excluded.last_score,
                notes = excluded.notes,
                last_practiced_at = excluded.last_practiced_at,
                next_review_at = excluded.next_review_at
            """,
            (
                clean_slug,
                title.strip(),
                domain.strip().lower() or "general",
                tier,
                status,
                new_streak,
                score,
                notes.strip(),
                now_str,
                next_str,
            ),
        )
        conn.execute(
            "INSERT INTO review_history (slug, tier, score, notes, reviewed_at) VALUES (?, ?, ?, ?, ?)",
            (clean_slug, tier, score, notes.strip(), now_str),
        )
        conn.commit()

    tier_label = {1: "Tier 1 (AI-Generated)", 2: "Tier 2 (AI-Audited)", 3: "Tier 3 (Solo-Authored)"}[tier]
    lines = [
        "MASTERY LOG UPDATED",
        "=" * 56,
        f"Concept:       {title.strip()} ({clean_slug})",
        f"Domain:        {domain.strip().lower() or 'general'}",
        f"Attribution:   {tier_label}",
        f"Score:         {score}/100",
        f"Status:        {status} (Solo Streak: {new_streak})",
        f"Next Review:   {next_review.strftime('%Y-%m-%d %H:%M UTC')} (+{interval_days}d)",
    ]
    if tier < 3:
        lines.append("Gate Notice:   Tier < 3 cannot advance past working_memory; blank-file solo rep required.")
    return "\n".join(lines)


def due_mastery_reviews(
    db_path: Path,
    include_all: bool = False,
    domain: Optional[str] = None,
    now_iso: Optional[str] = None,
) -> str:
    """List concepts currently due for spaced-repetition verification or summarize mastery state."""
    init_mastery_db(db_path)
    now = _utc_now(now_iso)
    now_str = now.isoformat()

    with closing(sqlite3.connect(db_path)) as conn:
        counts = dict(
            conn.execute("SELECT status, COUNT(*) FROM concepts GROUP BY status").fetchall()
        )
        query = (
            "SELECT slug, title, domain, tier, status, streak, last_score, next_review_at "
            "FROM concepts WHERE 1=1"
        )
        params: list[str] = []
        if not include_all:
            query += " AND status != 'durable_mastery' AND next_review_at <= ?"
            params.append(now_str)
        if domain:
            query += " AND domain = ?"
            params.append(domain.strip().lower())
        query += " ORDER BY next_review_at ASC"
        rows = conn.execute(query, params).fetchall()

    total_wm = counts.get("working_memory", 0)
    total_sched = counts.get("scheduled_review", 0)
    total_dur = counts.get("durable_mastery", 0)

    header = (
        f"ENGINEERING MASTERY & SPACED REPETITION QUEUE\n"
        f"Summary -> working_memory: {total_wm} | scheduled_review: {total_sched} | durable_mastery: {total_dur}\n"
        + "=" * 78
    )
    if not rows:
        return f"{header}\nNo concepts due for blank-file review right now."

    lines = [header]
    for slug, title, dom, tier, status, streak, score, next_rev in rows:
        due_state = "DUE NOW" if next_rev <= now_str else f"Due {next_rev[:10]}"
        lines.append(
            f"[{due_state}] {slug} ({dom}) | {title} | Tier {tier} | {status} (streak={streak}, score={score})"
        )
    return "\n".join(lines)


def audit_task_debt(tracker_path: Path, max_checkboxes: int = 25) -> str:
    """Parse PROGRESS_TRACKER.md for real unchecked tasks and latest Open Task Debt items."""
    if not tracker_path.exists():
        return f"Error: Tracker not found at {tracker_path}"

    lines = tracker_path.read_text(encoding="utf-8", errors="replace").splitlines()
    in_template_section = False
    in_code_block = False
    current_heading = "Root"
    open_checkboxes: list[tuple[int, str, str]] = []
    latest_debt_block: list[str] = []
    latest_debt_heading = ""

    checkbox_re = re.compile(r"^\s*-\s+\[\s\]\s+(.+)$")
    debt_start_re = re.compile(r"^(Open Task Debt|Active Remaining Debt)\b", re.IGNORECASE)

    i = 0
    while i < len(lines):
        raw = lines[i]
        stripped = raw.strip()

        if stripped.startswith("```"):
            in_code_block = not in_code_block
            if not in_code_block:
                i += 1
                continue
        elif not in_code_block:
            if stripped.startswith(TEMPLATE_SECTION_HEADER):
                in_template_section = True
            elif in_template_section and stripped.startswith("## "):
                in_template_section = False

            if stripped.startswith("#"):
                current_heading = stripped.lstrip("# ").strip()

            if not in_template_section:
                m = checkbox_re.match(raw)
                if m:
                    open_checkboxes.append((i + 1, current_heading, m.group(1).strip()))

        if in_code_block and debt_start_re.match(stripped):
            captured: list[str] = []
            j = i + 1
            while j < len(lines) and not lines[j].strip().startswith("```"):
                item = lines[j].strip()
                if item:
                    captured.append(item)
                j += 1
            if captured:
                latest_debt_block = captured
                latest_debt_heading = current_heading
            i = j
            continue

        i += 1

    out = [
        "TASK DEBT & TRACKER AUDIT",
        f"Source: {tracker_path.name}",
        "=" * 72,
        f"Open Checkboxes (excluding daily template): {len(open_checkboxes)}",
    ]
    for line_no, sec, text in open_checkboxes[:max_checkboxes]:
        out.append(f"  - L{line_no} [{sec}]: {text[:95]}")
    if len(open_checkboxes) > max_checkboxes:
        out.append(f"  ... ({len(open_checkboxes) - max_checkboxes} more open checkboxes)")

    out.append("-" * 72)
    if latest_debt_block:
        out.append(f"Latest Rolled-Over Debt Block ({latest_debt_heading}):")
        for item in latest_debt_block:
            out.append(f"  {item}")
    else:
        out.append("Latest Rolled-Over Debt Block: None detected.")

    return "\n".join(out)
