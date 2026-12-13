#!/usr/bin/env python3
"""素材存档管理：去重、分类清洗、过期清理、渲染活跃清单。

数据：~/workspace/materials/data/entries.jsonl，每行一条 JSON。
保留期：实时类（yangmao 羊毛 / hotspot 热点）最多 7 天；
收藏钩子类（skill / collection 收藏 / essence 精帖）90 天（约三个月）；
other 其他 30 天。条目带 deadline 时，过期时间取 deadline 与保留期上限中更早者。

用法：
  materials_store.py add '<json>'        添加一条（自动去重：同 url 或同标题视为重复）
  materials_store.py add-many < file     从 stdin 批量添加，每行一条 JSON
  materials_store.py cleanup             清理过期条目，打印清理数
  materials_store.py render              重新渲染 active.md 与 essence-links.md
  materials_store.py stats               条目数、分类分布、存档占用空间
  materials_store.py list [category]     列出活跃条目（JSONL）

条目字段：category(必填), title(必填), url, source, summary, deadline(ISO日期或日期时间),
eligibility, angle, risk, tags(数组), author, heat, product(skill类: Muse/Claude/ChatGPT),
added(自动), used(布尔，SANG 用掉后标记)
"""
import hashlib
import json
import os
import sys
from datetime import datetime, timedelta, timezone

BASE = os.path.expanduser("~/workspace/materials")
DATA = os.path.join(BASE, "data", "entries.jsonl")
TZ = timezone(timedelta(hours=8))  # Asia/Shanghai

CATEGORIES = {
    "yangmao": "羊毛",
    "skill": "Skill",
    "hotspot": "时事热点",
    "collection": "收藏类",
    "essence": "精帖链接集",
    "other": "其他泛 AI 素材",
}
RETENTION_DAYS = {"yangmao": 7, "hotspot": 7, "skill": 90,
                  "collection": 90, "essence": 90, "other": 30}


def now():
    return datetime.now(TZ)


def load():
    entries = []
    if os.path.exists(DATA):
        with open(DATA, encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line:
                    entries.append(json.loads(line))
    return entries


def save(entries):
    os.makedirs(os.path.dirname(DATA), exist_ok=True)
    tmp = DATA + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        for e in entries:
            f.write(json.dumps(e, ensure_ascii=False) + "\n")
    os.replace(tmp, DATA)


def parse_dt(s):
    if not s:
        return None
    s = str(s).strip()
    for fmt in ("%Y-%m-%dT%H:%M:%S%z", "%Y-%m-%dT%H:%M%z", "%Y-%m-%d %H:%M",
                "%Y-%m-%d"):
        try:
            dt = datetime.strptime(s, fmt)
            if dt.tzinfo is None:
                dt = dt.replace(tzinfo=TZ)
                if fmt == "%Y-%m-%d":
                    dt = dt.replace(hour=23, minute=59, second=59)
            return dt
        except ValueError:
            continue
    return None


def expiry(e):
    added = parse_dt(e.get("added")) or now()
    limit = added + timedelta(days=RETENTION_DAYS.get(e["category"], 30))
    dl = parse_dt(e.get("deadline"))
    if dl and dl < limit:
        return dl
    return limit


def is_active(e, at=None):
    at = at or now()
    return not e.get("used") and expiry(e) > at


def key_of(e):
    url = (e.get("url") or "").strip().rstrip("/").lower()
    if url:
        return "url:" + hashlib.sha1(url.encode()).hexdigest()
    title = "".join((e.get("title") or "").split()).lower()
    return "title:" + hashlib.sha1(title.encode()).hexdigest()


def add(entries, raw):
    e = dict(raw)
    cat = e.get("category")
    if cat not in CATEGORIES:
        return None, f"未知类目 {cat!r}，须为 {list(CATEGORIES)}"
    if not (e.get("title") or "").strip():
        return None, "缺 title"
    e["added"] = now().isoformat(timespec="seconds")
    e.setdefault("used", False)
    k = key_of(e)
    for old in entries:
        if key_of(old) == k and is_active(old):
            # 重复：更新可变字段，保留原 added
            for field in ("deadline", "eligibility", "summary", "risk", "heat"):
                if e.get(field):
                    old[field] = e[field]
            return old, "duplicate-updated"
    entries.append(e)
    return e, "added"


def cleanup(entries):
    at = now()
    kept = [e for e in entries if is_active(e, at)]
    removed = len(entries) - len(kept)
    return kept, removed


def fmt_entry(e):
    parts = [f"- **{e['title']}**"]
    if e.get("author"):
        parts[0] += f"（{e['author']}）"
    if e.get("summary"):
        parts.append(e["summary"])
    meta = []
    if e.get("deadline"):
        meta.append(f"截止 {e['deadline']}")
    if e.get("eligibility"):
        meta.append(f"资格：{e['eligibility']}")
    if e.get("heat"):
        meta.append(f"热度：{e['heat']}")
    if e.get("risk"):
        meta.append(f"风险：{e['risk']}")
    if e.get("angle"):
        meta.append(f"角度：{e['angle']}")
    if meta:
        parts.append("；".join(meta))
    if e.get("url"):
        parts.append(e["url"])
    return " — ".join(parts)


def render(entries):
    at = now()
    active = [e for e in entries if is_active(e, at)]
    lines = ["# 活跃素材清单（未过期、未用掉）", "",
             f"更新：{at.strftime('%Y-%m-%d %H:%M')}（Asia/Shanghai）。"
             "实时类保留 7 天，收藏钩子类保留 90 天，到期自动清理。", ""]
    for cat, label in CATEGORIES.items():
        items = [e for e in active if e["category"] == cat]
        if cat == "essence":
            continue
        lines.append(f"## {label}（{len(items)}）")
        if cat == "skill":
            for product in ("Muse", "Claude", "ChatGPT", None):
                sub = [e for e in items if e.get("product") == product]
                if sub:
                    lines.append(f"### {product or '其他'}")
                    lines += [fmt_entry(e) for e in sub]
        else:
            lines += [fmt_entry(e) for e in items] or ["- （暂无）"]
        lines.append("")
    with open(os.path.join(BASE, "active.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    essence = [e for e in active if e["category"] == "essence"]
    lines = ["# 精帖链接集（按方向标签）", "",
             f"更新：{at.strftime('%Y-%m-%d %H:%M')}。保留 90 天，"
             "SANG 按周/月整理发布，发过的批次在此标注。", ""]
    tags = {}
    for e in essence:
        for t in (e.get("tags") or ["未分类"]):
            tags.setdefault(t, []).append(e)
    for tag in sorted(tags):
        lines.append(f"## {tag}（{len(tags[tag])}）")
        lines += [fmt_entry(e) for e in tags[tag]]
        lines.append("")
    if not essence:
        lines.append("- （暂无）")
    with open(os.path.join(BASE, "essence-links.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    return len(active)


def stats(entries):
    at = now()
    active = [e for e in entries if is_active(e, at)]
    total_bytes = 0
    for root, _dirs, files in os.walk(BASE):
        for name in files:
            total_bytes += os.path.getsize(os.path.join(root, name))
    by_cat = {}
    for e in active:
        by_cat[e["category"]] = by_cat.get(e["category"], 0) + 1
    soon = [e for e in active
            if expiry(e) - at <= timedelta(hours=24)]
    return {"active": len(active), "by_category": by_cat,
            "expiring_24h": [e["title"] for e in soon],
            "archive_bytes": total_bytes,
            "archive_mb": round(total_bytes / 1048576, 3)}


def verify(entries):
    """机械核验：字段完整性、截止时间、链接存活。
    网络不可达只标 unverified（本机出口常连不上，不等于链接死了），
    只有明确 404/410 才标 dead。官方条款核实仍由模型做。"""
    import urllib.error
    import urllib.request
    at = now()
    issues = []
    for e in entries:
        if not is_active(e, at):
            continue
        title = e["title"]
        if e["category"] == "yangmao" and not e.get("deadline") \
                and not e.get("eligibility"):
            issues.append({"title": title, "issue": "羊毛缺截止时间和资格条件"})
        if e["category"] == "skill" and e.get("product") not in (
                "Muse", "Claude", "ChatGPT"):
            issues.append({"title": title, "issue": "Skill 未标产品分组"})
        if e["category"] == "essence" and not (
                e.get("author") and e.get("url") and e.get("tags")):
            issues.append({"title": title, "issue": "精帖缺作者/链接/方向标签"})
        dl = parse_dt(e.get("deadline"))
        if e.get("deadline") and dl is None:
            issues.append({"title": title, "issue": f"截止时间无法解析: {e['deadline']}"})
        elif dl and dl <= at:
            issues.append({"title": title, "issue": "截止时间已过，应清理"})
        url = (e.get("url") or "").strip()
        if url.startswith("http"):
            req = urllib.request.Request(url, method="HEAD", headers={
                "User-Agent": "Mozilla/5.0 (materials-verify)"})
            try:
                with urllib.request.urlopen(req, timeout=8) as resp:
                    if resp.status >= 400:
                        issues.append({"title": title,
                                       "issue": f"链接返回 {resp.status}"})
            except urllib.error.HTTPError as ex:
                if ex.code in (404, 410):
                    issues.append({"title": title, "issue": f"链接已失效 {ex.code}"})
                elif ex.code in (403, 405, 429):
                    pass  # 站点拒绝 HEAD/机器人，不算失效
                else:
                    issues.append({"title": title, "issue": f"链接返回 {ex.code}"})
            except Exception:
                issues.append({"title": title, "issue": "链接本机不可达（未验证，不等于失效）"})
    return issues


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 1
    cmd = argv[1]
    entries = load()
    if cmd == "add":
        e, status = add(entries, json.loads(argv[2]))
        if e is None:
            print(json.dumps({"ok": False, "error": status}, ensure_ascii=False))
            return 1
        save(entries)
        print(json.dumps({"ok": True, "status": status, "title": e["title"]},
                         ensure_ascii=False))
    elif cmd == "add-many":
        results = []
        for line in sys.stdin:
            line = line.strip()
            if not line:
                continue
            e, status = add(entries, json.loads(line))
            results.append({"status": status,
                            "title": e["title"] if e else None})
        save(entries)
        print(json.dumps(results, ensure_ascii=False))
    elif cmd == "cleanup":
        kept, removed = cleanup(entries)
        save(kept)
        print(json.dumps({"removed": removed, "kept": len(kept)},
                         ensure_ascii=False))
    elif cmd == "render":
        n = render(entries)
        print(json.dumps({"rendered_active": n}, ensure_ascii=False))
    elif cmd == "stats":
        print(json.dumps(stats(entries), ensure_ascii=False))
    elif cmd == "verify":
        print(json.dumps(verify(entries), ensure_ascii=False))
    elif cmd == "list":
        cat = argv[2] if len(argv) > 2 else None
        for e in entries:
            if is_active(e) and (cat is None or e["category"] == cat):
                print(json.dumps(e, ensure_ascii=False))
    else:
        print(f"未知命令 {cmd}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
