#!/usr/bin/env python3
"""Deterministic CSDN export converter + unwatermarked image localizer for deepkevin0122.github.io."""
from __future__ import annotations

import concurrent.futures
import json
import mimetypes
import os
import re
from pathlib import Path
from typing import Dict, List, Tuple
from urllib.parse import urlsplit, urlunsplit

import requests

SITE_ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = Path("/Users/deepkevin/.gemini/antigravity/brain/1d23b5c7-d2f7-4afa-846f-746ae844a457/browser_sandbox/outputs")
BLOG_OUT = SITE_ROOT / "src" / "content" / "blog"
IMG_OUT = SITE_ROOT / "public" / "images" / "csdn"
LEGACY_JSON_OUT = SITE_ROOT / "src" / "data" / "csdn_legacy_archive.json"

RESEARCH_IDS = {
    "165492674",
    "165485364",
    "165455684",
    "161830840",
    "161859917",
    "147767369",
}

SESSION = requests.Session()
SESSION.headers.update({
    "Referer": "https://blog.csdn.net/",
    "User-Agent": (
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
    ),
})


def load_catalog() -> Tuple[List[List[str]], Dict[str, List[str]]]:
    catalog: List[List[str]] = []
    for step in [22, 24, 26, 28, 30, 32, 34, 36, 38, 43]:
        with open(OUT_DIR / f"step_{step}.json", encoding="utf-8") as f:
            catalog.extend(json.load(f)["value"]["items"])
    by_id = {it[0]: it for it in catalog}
    return catalog, by_id


def load_verified_md_pairs(catalog: List[List[str]]) -> List[Tuple[str, str]]:
    md_by_date = sorted([it for it in catalog if it[3] == "md"], key=lambda x: x[2], reverse=True)

    before_70: List[Tuple[str, str]] = []
    d54 = json.loads((OUT_DIR / "step_54.json").read_text(encoding="utf-8"))
    before_70.append(("165492674", d54["downloads_completed"][0]["savePath"]))

    d63 = json.loads((OUT_DIR / "step_63.json").read_text(encoding="utf-8"))
    for aid, dl in zip(d63["value"]["exportedIds"], d63["downloads_completed"]):
        before_70.append((aid, dl["savePath"]))

    for step in [66, 68]:
        d = json.loads((OUT_DIR / f"step_{step}.json").read_text(encoding="utf-8"))
        for exp, dl in zip(d["value"]["exported"], d["downloads_completed"]):
            assert os.path.basename(dl["savePath"]) == exp["file"], f"Mismatch in step_{step}"
            before_70.append((exp["id"], dl["savePath"]))

    after_70: List[Tuple[str, str]] = []
    for step in [72, 74, 76]:
        d = json.loads((OUT_DIR / f"step_{step}.json").read_text(encoding="utf-8"))
        for exp, dl in zip(d["value"]["exported"], d["downloads_completed"]):
            assert os.path.basename(dl["savePath"]) == exp["file"], f"Mismatch in step_{step}"
            after_70.append((exp["id"], dl["savePath"]))

    used_before = {p[0] for p in before_70}
    used_after = {p[0] for p in after_70}
    rem_70 = [it[0] for it in md_by_date if it[0] not in used_before and it[0] not in used_after]
    d70 = json.loads((OUT_DIR / "step_70.json").read_text(encoding="utf-8"))
    assert len(rem_70) == 15 and len(d70["downloads_completed"]) == 15, f"step_70 mismatch: {len(rem_70)}"
    step_70_pairs = [(aid, dl["savePath"]) for aid, dl in zip(rem_70, d70["downloads_completed"])]

    all_pairs = before_70 + step_70_pairs + after_70
    assert len(all_pairs) == 96, f"Expected 96 pairs, got {len(all_pairs)}"
    assert len({p[0] for p in all_pairs}) == 96, "Duplicate article IDs"
    assert len({p[1] for p in all_pairs}) == 96, "Duplicate savePaths"
    return all_pairs


def infer_tags(aid: str, title: str, dt: str) -> Tuple[str, List[str]]:
    year = int(dt[:4])
    tl = title.lower()
    tags: List[str] = []

    if aid in RESEARCH_IDS:
        era = "research"
    elif year >= 2022:
        era = "algorithms"
    else:
        era = "oi-archive"

    if any(k in tl for k in ["rl", "hil-serl", "robotic", "manipulation", "reinforcement"]):
        tags.append("Robotics & RL")
    if any(k in tl for k in ["vla", "vlm", "foundation model"]):
        tags.append("VLA & VLM")
    if any(k in tl for k in ["鞅", "停时", "概率", "期望", "斯特林", "卡特兰", "组合", "burnside", "polya", "反演", "多项式", "生成函数", "powerful"]):
        tags.append("Math & Combinatorics")
    if any(k in tl for k in ["cf", "codeforces"]):
        tags.append("Codeforces")
    if "atcoder" in tl or "agc" in tl:
        tags.append("AtCoder")
    if "icpc" in tl:
        tags.append("ICPC")
    if any(k in tl for k in ["nim", "博弈", "sg"]):
        tags.append("Game Theory")
    if any(k in tl for k in ["树", "图", "流", "kmp", "manacher", "sam", "pam", "tree", "stoer", "gomory", "bitset"]):
        tags.append("Algorithms & Data Structures")
    if not tags:
        tags.append("Competitive Programming" if era != "research" else "Research Notes")
    return era, tags[:4]


def extract_summary(md: str, fallback: str) -> str:
    lines = []
    in_code = False
    for raw in md.splitlines():
        s = raw.strip()
        if s.startswith("```"):
            in_code = not in_code
            continue
        if in_code or not s:
            continue
        if s.startswith("#") or s.startswith("![") or s.startswith(">") or s.startswith("---"):
            continue
        if re.match(r"^\[Portal\]\(", s, re.I):
            continue
        # Strip inline markdown/math noise
        clean = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", s)
        clean = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", clean)
        clean = re.sub(r"\$\$?([^$]+)\$\$?", r"\1", clean)
        clean = re.sub(r"[`*_~<>]", "", clean)
        clean = re.sub(r"\s+", " ", clean).strip()
        if len(clean) >= 8:
            lines.append(clean)
        if sum(len(x) for x in lines) >= 150:
            break
    joined = " ".join(lines).strip()
    if not joined:
        joined = fallback
    if len(joined) > 155:
        joined = joined[:152].rstrip() + "..."
    return joined


def guess_ext(url_path: str, content_type: str) -> str:
    ext = Path(url_path).suffix.lower()
    if ext in {".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg"}:
        return ".jpg" if ext == ".jpeg" else ext
    ct = (content_type or "").split(";")[0].strip().lower()
    guessed = mimetypes.guess_extension(ct) if ct.startswith("image/") else None
    if guessed in {".jpe", ".jpeg"}:
        return ".jpg"
    return guessed if guessed in {".png", ".jpg", ".gif", ".webp", ".svg"} else ".png"


def download_image(aid: str, idx: int, raw_url: str) -> Tuple[str, str]:
    parsed = urlsplit(raw_url)
    # Strip fragment (#pic_center) and try clean URL without ?x-oss-process watermark first
    no_frag = urlunsplit((parsed.scheme, parsed.netloc, parsed.path, parsed.query, ""))
    no_query = urlunsplit((parsed.scheme, parsed.netloc, parsed.path, "", ""))

    candidates = [no_query] if (parsed.query and "x-oss-process" in parsed.query) else [no_frag]
    if no_frag not in candidates:
        candidates.append(no_frag)

    for url in candidates:
        try:
            r = SESSION.get(url, timeout=15)
            ct = r.headers.get("Content-Type", "")
            if r.status_code == 200 and len(r.content) >= 100 and ("image" in ct or not ct.startswith("text/html")):
                ext = guess_ext(parsed.path, ct)
                dst_dir = IMG_OUT / aid
                dst_dir.mkdir(parents=True, exist_ok=True)
                fname = f"img_{idx:02d}{ext}"
                (dst_dir / fname).write_bytes(r.content)
                return raw_url, f"/images/csdn/{aid}/{fname}"
        except Exception:
            continue
    return raw_url, raw_url


def clean_markdown(raw_md: str) -> str:
    txt = raw_md.replace("\r\n", "\n").replace("\r", "\n")
    txt = txt.replace("\u200b", "")
    # Remove CSDN @[TOC] macro lines
    txt = re.sub(r"(?im)^\s*@\[toc\](?:\([^)]*\))?\s*$", "", txt)
    # Ensure space after markdown heading hashes (#正题 -> # 正题) while avoiding code blocks
    out_lines = []
    in_code = False
    for line in txt.split("\n"):
        if line.strip().startswith("```"):
            in_code = not in_code
            out_lines.append(line)
            continue
        if not in_code:
            line = re.sub(r"^(#{1,6})([^\s#])", r"\1 \2", line)
        out_lines.append(line)
    return "\n".join(out_lines).strip() + "\n"


def main() -> None:
    BLOG_OUT.mkdir(parents=True, exist_ok=True)
    IMG_OUT.mkdir(parents=True, exist_ok=True)
    LEGACY_JSON_OUT.parent.mkdir(parents=True, exist_ok=True)

    catalog, by_id = load_catalog()
    pairs = load_verified_md_pairs(catalog)

    # First pass: read & collect all CSDN images across all 96 posts
    md_contents: Dict[str, str] = {}
    img_jobs: List[Tuple[str, int, str]] = []
    md_img_re = re.compile(r"https?://[^\s)\"'>]+csdnimg\.cn[^\s)\"'>]*")

    for aid, fp in pairs:
        raw = Path(fp).read_text(encoding="utf-8-sig", errors="replace")
        cleaned = clean_markdown(raw)
        md_contents[aid] = cleaned
        seen_urls: List[str] = []
        for u in md_img_re.findall(cleaned):
            if u not in seen_urls:
                seen_urls.append(u)
        for idx, u in enumerate(seen_urls, start=1):
            img_jobs.append((aid, idx, u))

    print(f"Downloading {len(img_jobs)} CSDN image references across 96 posts...")
    url_map: Dict[Tuple[str, str], str] = {}
    ok_imgs = 0
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
        futs = {ex.submit(download_image, aid, idx, u): (aid, u) for aid, idx, u in img_jobs}
        for fut in concurrent.futures.as_completed(futs):
            aid, orig_u = futs[fut]
            _, local_u = fut.result()
            url_map[(aid, orig_u)] = local_u
            if local_u.startswith("/images/csdn/"):
                ok_imgs += 1

    print(f"Localized images: {ok_imgs}/{len(img_jobs)}")

    # Write 96 Markdown blog posts
    for old_md in BLOG_OUT.glob("csdn-*.md"):
        old_md.unlink()

    for aid, _ in pairs:
        _, title, dt, _ = by_id[aid]
        body = md_contents[aid]
        for (k_aid, orig_u), local_u in url_map.items():
            if k_aid == aid and local_u != orig_u:
                body = body.replace(orig_u, local_u)
        era, tags = infer_tags(aid, title, dt)
        summary = extract_summary(body, title)
        orig_url = f"https://blog.csdn.net/Deep_Kevin/article/details/{aid}"

        fm = "\n".join([
            "---",
            f"title: {json.dumps(title, ensure_ascii=False)}",
            f"date: {json.dumps(dt[:10], ensure_ascii=False)}",
            f"datetime: {json.dumps(dt, ensure_ascii=False)}",
            f"summary: {json.dumps(summary, ensure_ascii=False)}",
            f"era: {json.dumps(era, ensure_ascii=False)}",
            f"tags: {json.dumps(tags, ensure_ascii=False)}",
            f"originalUrl: {json.dumps(orig_url, ensure_ascii=False)}",
            "---",
            "",
        ])
        (BLOG_OUT / f"csdn-{aid}.md").write_text(fm + body, encoding="utf-8")

    # Write 468 legacy rich-text catalog entries sorted by date descending
    legacy_items = sorted([it for it in catalog if it[3] != "md"], key=lambda x: x[2], reverse=True)
    legacy_payload = [
        {
            "id": it[0],
            "title": it[1],
            "date": it[2][:10],
            "year": it[2][:4],
            "url": f"https://blog.csdn.net/Deep_Kevin/article/details/{it[0]}",
        }
        for it in legacy_items
    ]
    LEGACY_JSON_OUT.write_text(json.dumps(legacy_payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    print(f"DONE: Wrote 96 Markdown posts to {BLOG_OUT} and {len(legacy_payload)} legacy archive entries to {LEGACY_JSON_OUT}")


if __name__ == "__main__":
    main()
