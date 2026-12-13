# -*- coding: utf-8 -*-
"""Dual-target standalone bundler from a Single Source of Truth (pylingo-app/src/template.html).

Running this script builds BOTH independent standalone HTML bundles in one step:
  1) Personal bundle (`pylingo-app/index.html`):
     Full 4-subject personal study archive (640 questions, 100 hand-coding, 42 cram cards, 4 notes).
  2) Public / Portfolio bundle (`public-app/index.html`):
     Copyright- & trademark-safe original brand (`QuestNote`) with self-authored sample subjects only.
"""
import copy
import json
import os
import re

APP_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.dirname(APP_DIR)
SRC_DIR = os.path.join(APP_DIR, "src")
TEMPLATE_PATH = os.path.join(SRC_DIR, "template.html")

PUBLIC_DIR = os.path.join(ROOT_DIR, "public-app")

# Cohesive WCAG AA (>= 5.0:1) tonal palettes shared across builds
PALETTE_BLUE = {
    "accent": "#1d4ed8", "dark": "#1e3a8a",
    "textLight": "#1e40af", "textDark": "#93c5fd",
    "softLight": "#dbeafe", "softDark": "rgba(59, 130, 246, 0.22)",
    "steps": [
        {"bg": "#1d4ed8", "dark": "#1e3a8a"},
        {"bg": "#2563eb", "dark": "#1d4ed8"},
        {"bg": "#3730a3", "dark": "#1e1b4b"},
        {"bg": "#1e40af", "dark": "#172554"},
    ],
}
PALETTE_EMERALD = {
    "accent": "#047857", "dark": "#064e3b",
    "textLight": "#065f46", "textDark": "#6ee7b7",
    "softLight": "#d1fae5", "softDark": "rgba(16, 185, 129, 0.22)",
    "steps": [
        {"bg": "#047857", "dark": "#064e3b"},
        {"bg": "#0f766e", "dark": "#134e4a"},
        {"bg": "#065f46", "dark": "#022c22"},
        {"bg": "#115e59", "dark": "#042f2e"},
    ],
}
PALETTE_AMBER = {
    "accent": "#b45309", "dark": "#78350f",
    "textLight": "#9a3412", "textDark": "#fcd34d",
    "softLight": "#fef3c7", "softDark": "rgba(245, 158, 11, 0.22)",
    "steps": [
        {"bg": "#b45309", "dark": "#78350f"},
        {"bg": "#9a3412", "dark": "#7c2d12"},
        {"bg": "#92400e", "dark": "#451a03"},
        {"bg": "#c2410c", "dark": "#7c2d12"},
    ],
}
PALETTE_VIOLET = {
    "accent": "#6d28d9", "dark": "#4c1d95",
    "textLight": "#5b21b6", "textDark": "#c4b5fd",
    "softLight": "#ede9fe", "softDark": "rgba(139, 92, 246, 0.22)",
    "steps": [
        {"bg": "#6d28d9", "dark": "#4c1d95"},
        {"bg": "#7c3aed", "dark": "#5b21b6"},
        {"bg": "#5b21b6", "dark": "#3b0764"},
        {"bg": "#4f46e5", "dark": "#312e81"},
    ],
}

BUILD_TARGETS = [
    {
        "name": "personal",
        "output_path": os.path.join(APP_DIR, "index.html"),
        "subject_sources": [
            (os.path.join(APP_DIR, "data", "writing_subject.json"), os.path.join(APP_DIR, "notes", "writing_notes.md")),
            (os.path.join(APP_DIR, "data", "math_subject.json"), os.path.join(APP_DIR, "notes", "math_notes.md")),
            (os.path.join(APP_DIR, "data", "web_subject.json"), os.path.join(APP_DIR, "notes", "web_notes.md")),
            (os.path.join(APP_DIR, "data", "python_subject.json"), os.path.join(APP_DIR, "notes", "python_notes.md")),
        ],
        "cram_sheets_path": os.path.join(APP_DIR, "data", "cram_sheets.json"),
        "handcoding_sources": {
            "web-prog-2026": os.path.join(APP_DIR, "data", "web_handcoding.json"),
            "python-2026": os.path.join(APP_DIR, "data", "python_handcoding.json"),
        },
        "app_config": {
            "brand": "PyLingo",
            "title": "PyLingo — 시험 대비 인터랙티브 학습 앱",
            "storageKey": "pylingo_state_v2",
            "accountsKey": "pylingo_accounts_v1",
            "userStoragePrefix": "pylingo_user_",
            "backupFormat": "pylingo-backup-v1",
            "backupPrefix": "pylingo-backup",
            "defaultThemeName": "듀오 그린",
            "shortLabels": {
                "writing-basics-2026": "기초글쓰기",
                "math-exam-2026": "확률과통계",
                "web-prog-2026": "웹프로그래밍",
                "python-2026": "파이썬프로그래밍",
            },
            "subjectPalettes": {
                "web-prog-2026": PALETTE_BLUE,
                "math-exam-2026": PALETTE_EMERALD,
                "writing-basics-2026": PALETTE_AMBER,
                "python-2026": PALETTE_VIOLET,
            },
            "codingSubjectIds": ["web-prog-2026", "python-2026"],
            "projectNotice": "개인 학습용 오프라인 단일 번들 · 모든 기록은 브라우저 localStorage에만 저장됩니다.",
            "isPublic": False,
        },
        "forbidden_terms": [],
    },
    {
        "name": "public",
        "output_path": os.path.join(PUBLIC_DIR, "index.html"),
        "subject_sources": [
            (os.path.join(PUBLIC_DIR, "data", "sample_algo_subject.json"), os.path.join(PUBLIC_DIR, "notes", "sample_algo_notes.md")),
            (os.path.join(PUBLIC_DIR, "data", "sample_python_subject.json"), os.path.join(PUBLIC_DIR, "notes", "sample_python_notes.md")),
        ],
        "cram_sheets_path": os.path.join(PUBLIC_DIR, "data", "cram_sheets.json"),
        "handcoding_sources": {
            "sample-python-2026": os.path.join(PUBLIC_DIR, "data", "sample_python_handcoding.json"),
        },
        "app_config": {
            "brand": "QuestNote",
            "title": "QuestNote — 인터랙티브 CS · 코딩 학습 플랫폼",
            "storageKey": "questnote_state_v1",
            "accountsKey": "questnote_accounts_v1",
            "userStoragePrefix": "questnote_user_",
            "backupFormat": "questnote-backup-v1",
            "backupPrefix": "questnote-backup",
            "defaultThemeName": "포레스트 그린",
            "shortLabels": {
                "sample-algo-2026": "알고리즘 기초",
                "sample-python-2026": "파이썬 기초",
            },
            "subjectPalettes": {
                "sample-algo-2026": PALETTE_EMERALD,
                "sample-python-2026": PALETTE_VIOLET,
            },
            "codingSubjectIds": ["sample-python-2026"],
            "projectNotice": "자체 제작 샘플 콘텐츠와 순수 HTML/CSS/JS로 구축한 개인 포트폴리오용 인터랙티브 학습 플랫폼입니다. 모든 기록은 서버 전송 없이 브라우저(localStorage)에만 저장됩니다.",
            "isPublic": True,
        },
        "forbidden_terms": ["pylingo", "duolingo", "듀오", "배한별", "이진관", "기초글쓰기", "확률과통계", "웹프로그래밍", "파이썬프로그래밍"],
    },
]


def safe_inline_json(obj) -> str:
    """Serialize compact JSON safely for inline <script> embedding."""
    raw = json.dumps(obj, ensure_ascii=False, separators=(",", ":"))
    return (
        raw.replace("</", "<\\/")
        .replace("\u2028", "\\u2028")
        .replace("\u2029", "\\u2029")
    )


def compact_markdown(text: str) -> str:
    """Lossless Markdown compaction: LF newlines, strip trailing spaces, collapse excess blanks."""
    lines = [ln.rstrip() for ln in text.replace("\r\n", "\n").split("\n")]
    cleaned = "\n".join(lines).strip()
    return re.sub(r"\n{3,}", "\n\n", cleaned)


def compact_subject(subj: dict) -> dict:
    """Return a clean copy of subject JSON with unused UI fields stripped."""
    s = copy.deepcopy(subj)
    s.pop("icon", None)
    return s


def minify_css(css: str) -> str:
    """Safely minify CSS while preserving calc() operators and media query spaces."""
    css = re.sub(r"/\*[\s\S]*?\*/", "", css)
    css = re.sub(r"\s+", " ", css)
    css = re.sub(r"\s*([{}:;,])\s*", r"\1", css)
    css = css.replace(";}", "}")
    css = re.sub(r"@media\s*\(", "@media (", css)
    css = re.sub(r"\band\(", "and (", css)
    return css.strip()


def compact_js_lines(js: str) -> str:
    """Safely strip standalone full-line // comments, blank lines, and leading indentation."""
    out = []
    for ln in js.replace("\r\n", "\n").split("\n"):
        stripped = ln.strip()
        if not stripped:
            continue
        if stripped.startswith("//"):
            continue
        out.append(stripped)
    return "\n".join(out)


def compact_template_html(tpl: str) -> str:
    """Compact HTML, CSS, and JS indentation on the build output without altering placeholders."""
    style_m = re.search(r"(<style>)([\s\S]*?)(</style>)", tpl)
    script_m = re.search(r"(<script>)([\s\S]*?)(</script>)", tpl)
    assert style_m and script_m, "Expected <style> and <script> blocks in template.html"

    head_html = tpl[: style_m.start()]
    css_min = minify_css(style_m.group(2))
    mid_html = tpl[style_m.end() : script_m.start()]
    js_min = compact_js_lines(script_m.group(2))
    tail_html = tpl[script_m.end() :]

    def compact_html_chunk(chunk: str) -> str:
        chunk = re.sub(r"<!--[\s\S]*?-->", "", chunk)
        lines = [ln.strip() for ln in chunk.replace("\r\n", "\n").split("\n") if ln.strip()]
        return "\n".join(lines)

    return (
        compact_html_chunk(head_html)
        + "\n<style>"
        + css_min
        + "</style>\n"
        + compact_html_chunk(mid_html)
        + "\n<script>\n"
        + js_min
        + "\n</script>\n"
        + compact_html_chunk(tail_html)
        + "\n"
    )


def validate_bundle_data(target_name: str, subjects: list, cram_sheets: dict, handcoding_by_subject: dict) -> None:
    """Fail fast on duplicate IDs or broken references before emitting index.html."""
    seen_subj, seen_unit, seen_lesson, seen_q, seen_cram, seen_hc = set(), set(), set(), set(), set(), set()
    for s in subjects:
        sid = s["id"]
        assert sid not in seen_subj, f"[{target_name}] Duplicate subject id: {sid}"
        seen_subj.add(sid)
        for u in s.get("units", []):
            uid = u["id"]
            assert uid not in seen_unit, f"[{target_name}] Duplicate unit id: {uid}"
            seen_unit.add(uid)
            for l in u.get("lessons", []):
                lid = l["id"]
                assert lid not in seen_lesson, f"[{target_name}] Duplicate lesson id: {lid}"
                seen_lesson.add(lid)
                for q in l.get("questions", []):
                    qid = q["id"]
                    assert qid not in seen_q, f"[{target_name}] Duplicate question id across subjects: {qid}"
                    seen_q.add(qid)
    for sid, sheet in cram_sheets.items():
        for c in sheet.get("cards", []):
            cid = c["id"]
            assert cid not in seen_cram, f"[{target_name}] Duplicate cram card id: {cid}"
            seen_cram.add(cid)
    for sid, hc in handcoding_by_subject.items():
        for it in hc.get("items", []):
            hid = it["id"]
            assert hid not in seen_hc, f"[{target_name}] Duplicate handcoding id: {hid}"
            seen_hc.add(hid)


def build_target(target: dict, compacted_tpl: str) -> None:
    subjects = []
    notes = {}

    for subj_path, note_path in target["subject_sources"]:
        if not os.path.exists(subj_path):
            raise FileNotFoundError(f"[{target['name']}] Subject JSON not found: {subj_path}")
        with open(subj_path, "r", encoding="utf-8") as f:
            subj = json.load(f)
        subjects.append(compact_subject(subj))
        if note_path and os.path.exists(note_path):
            with open(note_path, "r", encoding="utf-8") as f:
                notes[subj["id"]] = compact_markdown(f.read())

    cram_sheets = {}
    cram_path = target["cram_sheets_path"]
    if cram_path and os.path.exists(cram_path):
        with open(cram_path, "r", encoding="utf-8") as f:
            cram_sheets = json.load(f)

    handcoding_by_subject = {}
    for subj_id, hc_path in target["handcoding_sources"].items():
        if os.path.exists(hc_path):
            with open(hc_path, "r", encoding="utf-8") as f:
                handcoding_by_subject[subj_id] = json.load(f)

    validate_bundle_data(target["name"], subjects, cram_sheets, handcoding_by_subject)

    cfg = target["app_config"]
    out_html = compacted_tpl
    out_html = out_html.replace("__APP_TITLE__", cfg["title"])
    out_html = out_html.replace("__APP_BRAND__", cfg["brand"])
    out_html = out_html.replace("__APP_CONFIG_JSON__", safe_inline_json(cfg))
    out_html = out_html.replace("__BUILTIN_SUBJECTS_JSON__", safe_inline_json(subjects))
    out_html = out_html.replace("__BUILTIN_NOTES_JSON__", safe_inline_json(notes))
    out_html = out_html.replace("__BUILTIN_CRAM_SHEETS_JSON__", safe_inline_json(cram_sheets))
    out_html = out_html.replace("__BUILTIN_HANDCODING_MAP_JSON__", safe_inline_json(handcoding_by_subject))

    # Trademark & copyright safety gate for public distribution builds
    lower_out = out_html.lower()
    for term in target.get("forbidden_terms", []):
        assert term.lower() not in lower_out, f"[{target['name']}] Forbidden term leaked into bundle: {term!r}"

    os.makedirs(os.path.dirname(target["output_path"]), exist_ok=True)
    with open(target["output_path"], "w", encoding="utf-8") as f:
        f.write(out_html)

    print(f"[{target['name'].upper()}] Built {cfg['brand']}: {target['output_path']} ({os.path.getsize(target['output_path']):,} bytes)")
    for s in subjects:
        u = len(s["units"])
        l = sum(len(x["lessons"]) for x in s["units"])
        q = sum(len(y["questions"]) for x in s["units"] for y in x["lessons"])
        n_len = len(notes.get(s["id"], ""))
        c_cnt = len(cram_sheets.get(s["id"], {}).get("cards", []))
        hc_cnt = len(handcoding_by_subject.get(s["id"], {}).get("items", []))
        hc_note = f", handcoding={hc_cnt}" if hc_cnt else ""
        print(f"  - {s['id']} ({s['title']}): {u} units, {l} lessons, {q} questions, notes={n_len:,} chars, cram_cards={c_cnt}{hc_note}")


def main():
    with open(TEMPLATE_PATH, "r", encoding="utf-8") as f:
        tpl = f.read()

    for placeholder in (
        "__APP_TITLE__",
        "__APP_BRAND__",
        "__APP_CONFIG_JSON__",
        "__BUILTIN_SUBJECTS_JSON__",
        "__BUILTIN_NOTES_JSON__",
        "__BUILTIN_CRAM_SHEETS_JSON__",
        "__BUILTIN_HANDCODING_MAP_JSON__",
    ):
        assert placeholder in tpl, f"Missing placeholder in template.html: {placeholder}"

    compacted_tpl = compact_template_html(tpl)
    print(f"Template compacted: {len(tpl.encode('utf-8')):,} B -> {len(compacted_tpl.encode('utf-8')):,} B")

    for target in BUILD_TARGETS:
        build_target(target, compacted_tpl)


if __name__ == "__main__":
    main()
