# Fridge Rescue / 冰箱清仓

贴出冰箱现有食材和到期时间，先救最快过期的，再拼今晚到后天的三餐。默认不购物，缺什么只列最少的一两样。
Paste what is in your fridge and when it expires. Save what expires first, then build the next three meals from it — buying nothing by default.

## 解决什么问题 / What it solves

食材烂在冰箱里，多半不是不会做饭，是不知道先吃哪样。这个技能把顺序固定下来：按到期分三档 → 每餐锚定一样最急的食材 → 剩菜先行、只复热一次 → 排不进去的明说冻起来还是丢掉。过敏和忌口是硬规则，坏了的食材只给丢弃建议，不编库存、不做营养承诺。

Food rots because nobody decides what to eat first. This skill fixes the order: rank by expiry in three bands, anchor each meal on the most urgent item, use leftovers before raw ingredients (reheat once), and say plainly what to freeze or discard. Allergies are hard rules, spoiled food gets a discard note only, and stock is never invented.

## 怎么用 / How to use

把食材清单贴进来，一行一样，带上还剩几天最好，再说几个人吃、有什么忌口，问一句「冰箱清仓」即可。
Paste your inventory, one item per line with days left if you know them, plus headcount and any allergies, and ask for a fridge clean-out.

触发词 / Triggers: 冰箱清仓、剩菜怎么吃、食材快过期、清冰箱、what can I cook with this、use up leftovers、fridge clean-out。

清单很长时可先跑脚本排序 / For long lists, rank first with the script:

```bash
python3 scripts/fridge_rescue.py inventory.txt --lang zh --avoid 花生,虾
```

## 输出长什么样 / What you get

1. **先救这些**：🔴今天/明天、🟡2–4天、🟢还能放，按到期排
2. **三餐安排**：每餐菜名、用掉什么、做法三步、约多少分钟
3. **只买这两样（不买也行）**：最多两样，带不买的替代做法
4. **先冻起来 / 用不掉的**：冷冻或丢弃建议和原因
5. **注意**：过敏排除情况、默认有的家常调料

## 文件 / Files

- `SKILL.md` — 技能本体（中英双语规则、模板）
- `scripts/fridge_rescue.py` — 按到期排序、过敏排除、三餐锚点建议（无第三方依赖）
- `examples/zh-example.md` — 中文示例：剩饭+叶菜+鸡蛋清仓
- `examples/en-example.md` — English example: chicken, spinach, yogurt clean-out
- `tests/test_fridge_rescue.py` — 脚本测试
- `LICENSE` — MIT

示例均为虚构清单。Examples use fictional inventories.

## License

MIT
