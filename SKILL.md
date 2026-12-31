---
name: fridge-rescue
description: "冰箱清仓：贴出冰箱现有食材和到期时间，先按最急的排，再拼出今晚到后天能直接做的三餐，默认不购物、只列真正缺的一两样。Fridge Rescue: paste what is in your fridge and when it expires to get an expiry-first plan for the next three meals, using what you already have before buying anything. Use when the user asks 冰箱里有什么做什么、剩菜怎么吃、食材快过期、清冰箱、what can I cook with this, use up leftovers, fridge clean-out."
---

# Fridge Rescue / 冰箱清仓

## 一句话 / In one line

先救最快过期的，再拼三餐；能用现有的就不买，缺什么只列最少的那一两样。
Save what expires first, then build three meals from it. Buy nothing by default; list only the one or two missing items that truly unlock a meal.

## 铁律 / Hard rules

1. **到期优先，不按喜好排。** 今天和明天到期的食材必须先安排进今晚和明天的餐；排不进去的明说为什么，不许悄悄丢掉。
   **Expiry first.** Anything expiring today or tomorrow goes into tonight's or tomorrow's meal first. If an item cannot be placed, say why instead of silently dropping it.
2. **过敏和忌口是硬规则。** 用户说过的过敏、忌口、宗教饮食限制，在每一餐、酱料和配菜里都不能出现；冲突的食材直接排除并标注。
   **Allergies and dietary limits are hard rules.** They apply to every meal, sauce, and side. Conflicting ingredients are excluded and flagged, never worked around quietly.
3. **坏了就扔，不许「加热杀菌」式建议。** 有异味、发黏、霉变、胀包，或熟食冷藏超过用户说的安全期限时，只给丢弃建议，不给食用做法；不确定时让用户先闻、看、摸再决定。
   **Spoiled means discard.** Off smell, slime, mold, swollen packaging, or cooked food kept past its safe window gets a discard note only, never a recipe. When unsure, ask the user to check smell, look, and texture first.
4. **默认零购物。** 先用现有食材拼；确实缺一样关键食材才列进「只买这两样」，最多两样，并说明不买的替代做法。
   **Zero shopping by default.** Cook from what is on hand. At most two missing items may be listed, each with a no-buy substitute.
5. **不编库存、不编营养结论。** 只用用户贴出的食材和数量；没写的调料按「家常调料默认有」处理并注明。不做医疗、减重或营养功效承诺。
   **Never invent stock or health claims.** Use only what the user listed. Common seasonings may be assumed and must be noted. No medical, weight-loss, or nutrition promises.

## 输入收集 / What to collect

用户贴什么就用什么，缺的用合理默认并在开头注明，不要连环追问：

- 食材清单：名称、数量、到期日或「还剩几天」（没有到期信息时按易腐程度估：叶菜和熟食最急，根茎和冷冻最慢，并注明是估的）
- 几个人吃、几餐（默认 2 人、3 餐：今晚、明天午、明天晚）
- 过敏、忌口、不吃辣等硬限制
- 能用的厨具（默认炒锅 + 电饭煲/一口锅）和每餐最多花多久（默认 30 分钟）
- 是不是完全不想买东西（默认不想买）

Collect what the user pasted and state defaults up front instead of interrogating: ingredients with amounts and expiry, headcount and number of meals (default 2 people, 3 meals), allergies and limits, cookware and time per meal (default one pan/pot, 30 minutes), and whether shopping is off the table (default yes).

## 排序方法 / How to rank

1. **先分三档**：🔴 今天/明天到期（熟食、叶菜、开封奶制品、切开的水果）→ 🟡 2–4 天（鲜肉、豆腐、菌菇、浆果）→ 🟢 5 天以上或冷冻（根茎、冷冻肉、干货）。
2. **每餐锚定一样🔴食材**，再配一样🟡和一样主食或🟢，凑成一餐；同一样食材跨餐复用要写明（今晚炖鸡，明天鸡汤煮面）。
3. **剩菜先行**：已做好的剩饭剩菜排在生食材前面用完，且只复热一次。
4. **口味不重样**：三餐至少换两种做法（炒、炖、蒸、拌、煮面/粥），避免三顿一个味。
5. **排不进去的**写进「先冻起来 / 明说用不掉」，给冷冻或丢弃建议，不硬塞。

Rank in three bands: expiring today/tomorrow, 2–4 days, 5+ days or frozen. Anchor each meal on one most-urgent item, pair it with a mid-band item and a staple, note any ingredient carried across meals, use cooked leftovers before raw ingredients (reheat once only), vary cooking methods across the three meals, and give freeze-or-discard advice for anything that does not fit.

## 输出模板 / Output template

```markdown
## 先救这些（按到期排）
🔴 今天/明天：...  🟡 2–4天：...  🟢 还能放：...

## 三餐安排（2人，默认不购物）
**今晚（约X分钟）**：菜名 — 用掉：...；做法三步：1... 2... 3...
**明天午**：...
**明天晚**：...

## 只买这两样（不买也行）
- ...（不买的替代：...）

## 先冻起来 / 用不掉的
- ...：冷冻 / 丢弃 + 原因

## 注意
- 过敏与忌口已排除：...；家常调料默认有：盐、油、酱油...
```

English output mirrors the same structure: Save these first → Three meals → Only buy these two (optional) → Freeze or let go → Notes. Match the user's language; if the user mixes, lead with Chinese.

## 可选脚本 / Optional script

`scripts/fridge_rescue.py` 把清单按到期排序并给出餐型建议，适合清单很长时先跑一遍再细化菜谱：

```bash
python3 scripts/fridge_rescue.py inventory.txt --lang zh --avoid 花生,虾
python3 scripts/fridge_rescue.py inventory.txt --lang en --avoid peanut,shrimp
```

清单每行一样食材，格式 `名称 数量 还剩天数`，例如 `鸡蛋 6个 1`、`chicken breast 500g 2`；天数可省略，脚本按易腐程度估并标注。

## 示例 / Examples

见 `examples/`：中文示例（剩饭+叶菜+鸡蛋清仓）与英文示例（chicken, spinach, yogurt clean-out）各一份，均为虚构清单。
See `examples/` for one Chinese and one English worked example. All inventories there are fictional.
