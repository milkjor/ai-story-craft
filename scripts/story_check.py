#!/usr/bin/env python3
"""story_check.py - deterministic checks for a Harmon 8-step story skeleton.

Usage:
  python story_check.py <file.md|file.txt> [--min 140] [--max 240] [--step1-max 30]

Input format: one step per line/paragraph, starting with the step number 1-8,
e.g. "1（You）……", "**1（角色）** ……", "> **2（需要）** ……", "Step 3 · Go：……", "3. ……".
Counts only the step content (labels excluded). Chinese characters + letters/digits
are counted; punctuation and whitespace are not.

Exit code: 0 = no FAIL, 1 = at least one FAIL, 2 = parse error.
"""
import argparse
import re
import sys

STEP_NAMES = {1: "You 角色", 2: "Need 需要", 3: "Go 出发", 4: "Search 寻找",
              5: "Find 找到", 6: "Take 代价", 7: "Return 回归", 8: "Change 改变"}
LABEL_RE = re.compile(
    r"^\s*(?:>\s*)?(?:[-*]\s*)?(?:\*\*)?\s*(?:Step\s*)?([1-8])\s*"
    r"(?:[（(][^）)]{0,20}[）)]|[.、:：·]|\s)\s*(?:\*\*)?\s*"
    r"(?:(?:You|Need|Go|Search|Find|Take|Return|Change)?\s*[·:：]?\s*)?",
    re.IGNORECASE)
COUNT_RE = re.compile(r"[\u4e00-\u9fffA-Za-z0-9]")
SENT_RE = re.compile(r"[。！？!?…]+|\.(?=\s|$)")
THEN_WORDS = ["然后", "接着", "之后", "后来"]
VAGUE = {
    1: ["一个普通", "很普通", "一个男孩", "一个女孩", "一个人"],
    3: ["出发了", "突然就走"],
    4: ["一些困难", "一些挫折", "遇到了困难"],
    6: ["失去了很多", "付出了一些", "一些代价"],
    7: ["他回来了", "她回来了"],
    8: ["一切都好了", "成功了", "成长了", "幸福地生活"],
}


def read(path):
    raw = open(path, "rb").read()
    for enc in ("utf-8-sig", "utf-16", "gbk"):
        try:
            return raw.decode(enc)
        except UnicodeDecodeError:
            continue
    return raw.decode("utf-8", errors="replace")


def parse(text):
    steps, current = {}, None
    for line in text.splitlines():
        if not line.strip():
            current = None
            continue
        m = LABEL_RE.match(line)
        if m and line.strip()[:1] not in "|#":
            n = int(m.group(1))
            if n not in steps:
                current = n
                steps[n] = line[m.end():].strip()
                continue
        if current is not None and not line.strip().startswith(("|", "#", "【")):
            steps[current] += line.strip().lstrip(">").strip()
    return {k: re.sub(r"\*\*", "", v).strip() for k, v in steps.items()}


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description="Harmon 8 步故事骨架校验")
    ap.add_argument("file")
    ap.add_argument("--min", type=int, default=140)
    ap.add_argument("--max", type=int, default=240)
    ap.add_argument("--step1-max", type=int, default=30)
    a = ap.parse_args()

    steps = parse(read(a.file))
    if not steps:
        print("ERROR: 未识别到任何步骤（每步需以 1—8 的编号开头）")
        sys.exit(2)

    fails, warns = [], []
    missing = [n for n in range(1, 9) if n not in steps]
    if missing:
        fails.append(f"缺少步骤 {missing}（8 步必须清晰可辨，不能合并）")

    total, counts = 0, {}
    print(f"{'步骤':<12}{'字数':>4}{'句数':>4}  内容")
    for n in range(1, 9):
        if n not in steps:
            continue
        body = steps[n]
        c = len(COUNT_RE.findall(body))
        s = len([x for x in SENT_RE.split(body) if COUNT_RE.search(x)])
        counts[n] = c
        total += c
        print(f"{n} {STEP_NAMES[n]:<10}{c:>4}{s:>4}  {body[:28]}{'…' if len(body) > 28 else ''}")
        if s > 4:
            warns.append(f"Step {n} 有 {s} 句，建议每步 2—3 句")
        for w in VAGUE.get(n, []):
            if w in body:
                warns.append(f"Step {n} 出现笼统表述「{w}」，换成具体画面/行为")
        for w in THEN_WORDS:
            if w in body:
                warns.append(f"Step {n} 用了「{w}」连接——检查能否改成「但是 / 所以」的因果或冲突")
                break

    print(f"\n核心字数: {total}（目标 {a.min}—{a.max}）")
    if total < 100 or total > 300:
        fails.append(f"核心字数 {total}，落在评分低档（<100 或 >300）")
    elif total < a.min or total > a.max:
        warns.append(f"核心字数 {total}，不在 {a.min}—{a.max}（N2 字数控制只能拿中档）")

    if 1 in counts and counts[1] > a.step1_max:
        warns.append(f"Step 1 有 {counts[1]} 字，课程建议 ≤{a.step1_max} 字（别陷入设定狂魔）")
    present = [counts[n] for n in counts]
    if len(present) >= 6:
        avg = sum(present) / len(present)
        lopsided = [n for n in counts if counts[n] > avg * 2.2 or counts[n] < avg * 0.35]
        if lopsided:
            warns.append(f"Step {lopsided} 篇幅与其他步骤差距过大，8 步需大致均匀")
    if 2 in steps and 5 in steps:
        def bigrams(s):
            h = "".join(re.findall(r"[\u4e00-\u9fff]", s))
            return {h[i:i + 2] for i in range(len(h) - 1)}
        a2, a5 = bigrams(steps[2]), bigrams(steps[5])
        if a2 and len(a2 & a5) / len(a2) >= 0.3:
            warns.append("Step 5 与 Step 2 用词高度重合——检查 Find 是否只是 Want 的换个说法")

    print()
    for f in fails:
        print(f"FAIL  {f}")
    for w in warns:
        print(f"WARN  {w}")
    if not fails and not warns:
        print("PASS  全部检查通过")
    elif not fails:
        print("PASS  无硬性错误（WARN 需人工判断）")
    print("\n提示：Want≠Need 层面翻转、Step 8 呼应 Step 1、主题是否揭示，需人工按评分表判断。")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
