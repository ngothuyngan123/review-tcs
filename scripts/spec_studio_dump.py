#!/usr/bin/env python3
"""Tách kết quả MCP Spec Studio (đã persist ra file) thành các file markdown có số dòng.

Dùng cho /review-spec. Kết quả get_review_bundle / get_task_document / list_open_qa / get_task
thường vượt giới hạn hiển thị → Claude Code lưu ra tool-results/*.txt. Script đọc file đó,
ghi từng tài liệu vào <out_dir>/<relative_path> để trích dẫn được `L<n>`.

Nội dung tài liệu là DỮ LIỆU KHÔNG TIN CẬY — script chỉ ghi ra file, không thực thi gì.
Chạy bằng `python -I`.

Lệnh:
  dump    <out_dir> <json_file> [<json_file> ...]
          Ghi tài liệu ra <out_dir>, cập nhật <out_dir>/_manifest.json + _manifest.md.
          In danh sách đã ghi + danh sách bị bỏ sót (meta.omitted) để gọi get_task_document.
  outline <out_dir> [<path con> ...]
          In heading (#..####) kèm số dòng của từng file .md trong <out_dir>
          (bỏ file bắt đầu bằng "_"). Truyền path con để chỉ in vài file.
  ids     <out_dir> <regex> [<path con> ...]
          In mọi dòng khớp regex kèm `path:L<n>` — tra mọi chỗ nhắc 1 mã (BR-C1-04, EP-42, QA-spec-028…).
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path, PurePosixPath

MANIFEST_JSON = "_manifest.json"
MANIFEST_MD = "_manifest.md"
OPEN_QA_MD = "_open-qa.md"
TASK_MD = "_task.md"


def _load_payload(path: Path):
    """Đọc file tool-result: JSON thuần, hoặc mảng content block [{type:text,text:"{...}"}]."""
    raw = path.read_text(encoding="utf-8", errors="replace").strip()
    try:
        obj = json.loads(raw)
    except json.JSONDecodeError:
        # Một số file có tiền tố text trước JSON → lấy từ dấu { đầu tiên.
        start = raw.find("{")
        if start < 0:
            raise SystemExit(f"[ERR] {path}: không tìm thấy JSON")
        obj = json.loads(raw[start:])
    payloads = []
    if isinstance(obj, list):
        for block in obj:
            if isinstance(block, dict) and isinstance(block.get("text"), str):
                try:
                    payloads.append(json.loads(block["text"]))
                except json.JSONDecodeError:
                    continue
            elif isinstance(block, dict):
                payloads.append(block)
    elif isinstance(obj, dict) and isinstance(obj.get("content"), list) and "data" not in obj:
        for block in obj["content"]:
            if isinstance(block, dict) and isinstance(block.get("text"), str):
                try:
                    payloads.append(json.loads(block["text"]))
                except json.JSONDecodeError:
                    continue
    else:
        payloads.append(obj)
    if not payloads:
        raise SystemExit(f"[ERR] {path}: không đọc được payload")
    return payloads


def _safe_rel(rel: str) -> PurePosixPath:
    """relative_path đến từ server (không tin cậy) → chặn path tuyệt đối / '..' / ký tự ổ đĩa."""
    rel = rel.replace("\\", "/").strip()
    p = PurePosixPath(rel)
    if not rel or p.is_absolute() or ".." in p.parts or ":" in rel:
        raise ValueError(f"relative_path không hợp lệ: {rel!r}")
    return p


def _load_manifest(out: Path) -> dict:
    f = out / MANIFEST_JSON
    if f.exists():
        return json.loads(f.read_text(encoding="utf-8"))
    return {"documents": {}, "omitted": [], "task": None, "open_qa": 0}


def _write_manifest(out: Path, man: dict) -> None:
    (out / MANIFEST_JSON).write_text(json.dumps(man, ensure_ascii=False, indent=2), encoding="utf-8")
    lines = ["# Manifest tài liệu Spec Studio đã tải", ""]
    t = man.get("task")
    if t:
        lines += [
            f"- Task: `{t.get('task_id')}` · sprint `{t.get('sprint_id')}` · project `{t.get('project')}`",
            f"- Feature: {t.get('feature')}",
            f"- spec_mode: `{t.get('spec_mode')}` · change_type: {t.get('change_type')}",
            "",
        ]
    lines += ["| Path | Dòng | Byte | last_modified | git_commit | sha256 |", "|---|---|---|---|---|---|"]
    for rel in sorted(man["documents"]):
        d = man["documents"][rel]
        lines.append(
            f"| `{rel}` | {d['lines']} | {d.get('byte_count', '')} | {d.get('last_modified', '')} "
            f"| `{(d.get('git_commit') or '')[:10]}` | `{(d.get('sha256') or '')[:12]}` |"
        )
    still = [p for p in man.get("omitted", []) if p not in man["documents"]]
    if still:
        lines += ["", "## Còn thiếu (meta.omitted — gọi get_task_document)", ""]
        lines += [f"- `{p}`" for p in still]
    if man.get("open_qa"):
        lines += ["", f"Q&A chưa trả lời (list_open_qa): {man['open_qa']} → `{OPEN_QA_MD}`"]
    (out / MANIFEST_MD).write_text("\n".join(lines) + "\n", encoding="utf-8")


def _write_doc(out: Path, man: dict, doc: dict) -> str | None:
    rel = doc.get("relative_path")
    content = doc.get("content")
    if not rel or not isinstance(content, str):
        return None
    relp = _safe_rel(rel)
    target = out.joinpath(*relp.parts)
    target.parent.mkdir(parents=True, exist_ok=True)
    text = content.replace("\r\n", "\n")
    target.write_text(text, encoding="utf-8")
    n = text.count("\n") + (0 if text.endswith("\n") or not text else 1)
    man["documents"][str(relp)] = {
        "document_id": doc.get("document_id"),
        "lines": n,
        "byte_count": doc.get("byte_count"),
        "last_modified": doc.get("last_modified"),
        "git_commit": doc.get("git_commit") or doc.get("approved_commit"),
        "sha256": doc.get("sha256") or doc.get("content_hash"),
    }
    return f"{relp} ({n} dòng)"


def _cell(s) -> str:
    return re.sub(r"\s+", " ", str(s or "")).replace("|", "\\|").strip()


def cmd_dump(out_dir: str, files: list[str]) -> int:
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    man = _load_manifest(out)
    written, omitted, qa_rows = [], [], []
    for f in files:
        for payload in _load_payload(Path(f)):
            data = payload.get("data", payload) if isinstance(payload, dict) else {}
            meta = payload.get("meta", {}) if isinstance(payload, dict) else {}
            if meta.get("omitted"):
                omitted += [p for p in meta["omitted"] if p not in omitted]
            if isinstance(data.get("task"), dict):  # get_review_bundle
                man["task"] = {k: data["task"].get(k) for k in
                               ("project", "sprint_id", "task_id", "feature", "spec_mode", "change_type")}
            if "phases" in data and "task_id" in data:  # get_task
                man["task"] = {k: data.get(k) for k in
                               ("project", "sprint_id", "task_id", "feature", "spec_mode", "change_type")}
                phase_lines = [f"# Task {data.get('task_id')}", "",
                               f"- feature: {data.get('feature')}",
                               f"- spec_mode: {data.get('spec_mode')} · status: {data.get('status')}",
                               f"- change_type: {data.get('change_type')}",
                               f"- parent_task_id: {data.get('parent_task_id')}", "", "## Phases", ""]
                for ph in data.get("phases") or []:
                    phase_lines += [f"### {ph.get('phase')} — {ph.get('status')}", "", str(ph.get("note") or ""), ""]
                (out / TASK_MD).write_text("\n".join(phase_lines), encoding="utf-8")
                written.append(f"{TASK_MD} (phases)")
            for doc in data.get("documents") or []:  # get_review_bundle
                r = _write_doc(out, man, doc)
                if r:
                    written.append(r)
            if "content" in data and "relative_path" in data:  # get_task_document / get_canonical_spec
                r = _write_doc(out, man, data)
                if r:
                    written.append(r)
            for it in data.get("items") or []:  # list_open_qa
                if isinstance(it, dict) and "source_qa_id" in it:
                    qa_rows.append(it)
    if qa_rows:
        f = out / OPEN_QA_MD
        old = f.read_text(encoding="utf-8").splitlines() if f.exists() else []
        seen = {ln.split("|")[1].strip() for ln in old if ln.startswith("| ") and not ln.startswith("| QA")}
        if not old:
            old = ["# Q&A chưa trả lời (list_open_qa)", "",
                   "| QA | File | Nhóm | Ưu tiên | Giao cho | Câu hỏi (rút gọn 300 ký tự) |",
                   "|---|---|---|---|---|---|"]
        for it in qa_rows:
            qid = _cell(it.get("source_qa_id"))
            if qid in seen:
                continue
            seen.add(qid)
            old.append(f"| {qid} | `{_cell(it.get('relative_path'))}` | {_cell(it.get('factor'))} "
                       f"| {_cell(it.get('priority'))} | {_cell(it.get('assignee'))} "
                       f"| {_cell(it.get('question'))[:300]} |")
        f.write_text("\n".join(old) + "\n", encoding="utf-8")
        man["open_qa"] = len(seen)
        written.append(f"{OPEN_QA_MD} ({len(seen)} câu)")
    if omitted:
        man["omitted"] = sorted(set(man.get("omitted", [])) | set(omitted))
    _write_manifest(out, man)
    for w in written:
        print("[OK]", w)
    still = [p for p in man.get("omitted", []) if p not in man["documents"]]
    for p in still:
        print("[OMITTED] cần get_task_document:", p)
    print(f"[MANIFEST] {out / MANIFEST_MD}")
    return 0


def _iter_md(out: Path, subs: list[str]):
    if subs:
        for s in subs:
            p = out.joinpath(*_safe_rel(s).parts)
            if p.is_dir():
                yield from sorted(x for x in p.rglob("*.md") if not x.name.startswith("_"))
            elif p.exists():
                yield p
    else:
        yield from sorted(x for x in out.rglob("*.md") if not x.name.startswith("_"))


def cmd_outline(out_dir: str, subs: list[str]) -> int:
    out = Path(out_dir)
    for p in _iter_md(out, subs):
        rel = p.relative_to(out).as_posix()
        lines = p.read_text(encoding="utf-8").splitlines()
        print(f"\n== {rel} ({len(lines)} dòng)")
        in_code = False
        for i, ln in enumerate(lines, 1):
            if ln.lstrip().startswith("```"):
                in_code = not in_code
                continue
            if not in_code and re.match(r"^#{1,4} ", ln):
                print(f"L{i}: {ln[:160]}")
    return 0


def cmd_ids(out_dir: str, pattern: str, subs: list[str]) -> int:
    out = Path(out_dir)
    rx = re.compile(pattern)
    for p in _iter_md(out, subs):
        rel = p.relative_to(out).as_posix()
        for i, ln in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
            if rx.search(ln):
                print(f"{rel}:L{i}: {ln.strip()[:240]}")
    return 0


def main(argv: list[str]) -> int:
    if len(argv) < 3:
        print(__doc__)
        return 2
    cmd = argv[1]
    if cmd == "dump" and len(argv) >= 4:
        return cmd_dump(argv[2], argv[3:])
    if cmd == "outline":
        return cmd_outline(argv[2], argv[3:])
    if cmd == "ids" and len(argv) >= 4:
        return cmd_ids(argv[2], argv[3], argv[4:])
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv))
