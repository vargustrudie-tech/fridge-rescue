#!/usr/bin/env python3
"""Fridge Rescue: rank fridge inventory by expiry and suggest meal anchors.

Usage:
    python3 fridge_rescue.py inventory.txt --lang zh --avoid 花生,虾
    python3 fridge_rescue.py inventory.txt --lang en --avoid peanut,shrimp

Each line: name [amount] [days_left], e.g. "鸡蛋 6个 1" or "chicken 500g 2".
Days left may be omitted; perishability is then estimated and marked.
"""
import argparse
import re
import sys

# category -> keywords (Chinese + English). Order matters: first match wins.
CATEGORIES = [
    ("leftover", ["剩饭", "剩菜", "米饭", "rice", "leftover", "cooked"]),
    ("leafy", ["菠菜", "生菜", "白菜", "青菜", "香菜", "spinach", "lettuce", "herb", "cilantro"]),
    ("dairy", ["牛奶", "酸奶", "奶酪", "芝士", "milk", "yogurt", "cheese", "cream"]),
    ("egg", ["鸡蛋", "鸭蛋", "egg"]),
    ("protein", ["鸡", "牛肉", "猪肉", "鱼", "虾", "豆腐", "chicken", "beef", "pork", "fish", "shrimp", "tofu"]),
    ("veg", ["土豆", "胡萝卜", "洋葱", "番茄", "西红柿", "蘑菇", "菌", "黄瓜", "potato", "carrot", "onion", "tomato", "mushroom", "cucumber"]),
    ("fruit", ["苹果", "香蕉", "草莓", "蓝莓", "apple", "banana", "berry", "berries"]),
    ("staple", ["面条", "面", "馒头", "面包", "燕麦", "noodle", "pasta", "bread", "oat"]),
    ("frozen", ["冷冻", "速冻", "frozen"]),
]
# estimated days left when the user did not give one
ESTIMATE = {"leftover": 1, "leafy": 1, "dairy": 3, "egg": 7, "protein": 2,
            "veg": 5, "fruit": 3, "staple": 14, "frozen": 30, "other": 5}
MEAL_IDEAS = {
    "leftover": ("剩饭炒饭 / 剩菜热透配主食", "fried rice / reheated leftovers with a staple"),
    "leafy": ("蒜蓉快炒叶菜", "quick garlic greens"),
    "dairy": ("酸奶拌水果 / 奶香炖菜", "yogurt with fruit / creamy stew"),
    "egg": ("番茄炒蛋 / 蔬菜蛋饼", "tomato eggs / vegetable omelette"),
    "protein": ("一锅炖 / 快炒配蔬菜", "one-pot stew / stir-fry with vegetables"),
    "veg": ("炖菜或汤底", "stew or soup base"),
    "fruit": ("直接吃 / 拌酸奶", "eat fresh / with yogurt"),
    "staple": ("煮面 / 粥底", "noodles / congee base"),
    "frozen": ("解冻后炖或炒", "thaw, then stew or stir-fry"),
    "other": ("并入最近一餐", "fold into the nearest meal"),
}
TEXT = {
    "zh": {"title": "## 先救这些（按到期排）", "red": "🔴 今天/明天", "yellow": "🟡 2–4天",
           "green": "🟢 还能放", "excluded": "## 已按过敏/忌口排除", "meals": "## 三餐锚点（先定主角，再配菜）",
           "meal": ["今晚", "明天午", "明天晚"], "est": "（估）", "days": "还剩{}天",
           "empty": "清单为空：贴出食材，每行一样，例如「鸡蛋 6个 1」。"},
    "en": {"title": "## Save these first (by expiry)", "red": "🔴 Today/tomorrow", "yellow": "🟡 2-4 days",
           "green": "🟢 Keeps longer", "excluded": "## Excluded for allergy/diet", "meals": "## Meal anchors (star first, then pair)",
           "meal": ["Tonight", "Tomorrow lunch", "Tomorrow dinner"], "est": " (estimated)", "days": "{} day(s) left",
           "empty": "Empty list: paste ingredients, one per line, e.g. \"eggs 6 1\"."},
}


def categorize(name):
    low = name.lower()
    for cat, words in CATEGORIES:
        if any(w in low for w in words):
            return cat
    return "other"


def parse(lines):
    items = []
    for raw in lines:
        line = raw.strip(" \t-•·,，")
        if not line:
            continue
        m = re.search(r"(\d+)\s*(?:天|days?|d)?\s*$", line)
        days, estimated = None, False
        if m and not re.search(r"(g|kg|ml|l|个|克|斤|包|盒|瓶)$", line, re.I):
            days = int(m.group(1))
            line = line[: m.start()].strip()
        name = re.sub(r"\s*\d+(\.\d+)?\s*(g|kg|ml|l|个|克|斤|包|盒|瓶|pcs?)?\s*$", "", line, flags=re.I).strip() or line
        cat = categorize(name)
        if days is None:
            days, estimated = ESTIMATE[cat], True
        items.append({"name": name, "cat": cat, "days": days, "estimated": estimated})
    return items


def band(days):
    return "red" if days <= 1 else "yellow" if days <= 4 else "green"


def main(argv=None):
    ap = argparse.ArgumentParser(description="Fridge Rescue / 冰箱清仓")
    ap.add_argument("file", nargs="?", help="inventory file, or - for stdin")
    ap.add_argument("--lang", choices=["zh", "en"], default="zh")
    ap.add_argument("--avoid", default="", help="comma-separated allergies/limits")
    args = ap.parse_args(argv)
    t = TEXT[args.lang]
    text = sys.stdin.read() if not args.file or args.file == "-" else open(args.file, encoding="utf-8").read()
    items = parse(text.splitlines())
    if not items:
        print(t["empty"])
        return 1
    avoid = [a.strip().lower() for a in args.avoid.split(",") if a.strip()]
    excluded = [i for i in items if any(a in i["name"].lower() for a in avoid)]
    kept = sorted([i for i in items if i not in excluded], key=lambda i: (i["days"], i["name"]))
    print(t["title"])
    for b in ("red", "yellow", "green"):
        group = [i for i in kept if band(i["days"]) == b]
        if group:
            sep = "、" if args.lang == "zh" else ", "
            print(f"{t[b]}: " + sep.join(
                f"{i['name']} ({t['days'].format(i['days'])}{t['est'] if i['estimated'] else ''})" for i in group))
    if excluded:
        print(f"\n{t['excluded']}\n" + "、".join(i["name"] for i in excluded))
    print(f"\n{t['meals']}")
    anchors = [i for i in kept if band(i["days"]) != "green"][:3] or kept[:3]
    for label, item in zip(t["meal"], anchors):
        idea = MEAL_IDEAS[item["cat"]][0 if args.lang == "zh" else 1]
        print(f"- **{label}**：{item['name']} → {idea}" if args.lang == "zh"
              else f"- **{label}**: {item['name']} -> {idea}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
