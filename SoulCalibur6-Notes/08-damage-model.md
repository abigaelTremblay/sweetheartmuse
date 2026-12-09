# Damage Model — predicting combo damage without the lab

**Goal:** stop summing wiki values (always ~20% high) and stop needing training
mode for every route.

---

## 1. Combo scaling — FITTED FROM LAB DATA, not documented

⚠️ **The SuperCombo wiki does NOT document combo scaling.** No table exists on
`/System`. A web search returned a confident answer ("hit 2 = 100%, then -10%
per hit") — it cited **2XKO, SF6 and a generic calculator, zero SC6 sources**,
and it is **falsified by our own measurements** (it predicts 56 for
`3B`→`6KA`; the real value is 47). **Discard it.**

### The model

```
total = d1  +  floor(d2 x M2)  +  floor(d3 x M3)  +  ...
```

- **Hit 1 always deals full listed damage.**
- **Each later hit is scaled, then FLOORED** (rounded down).

| Hit | Multiplier |
|---|---|
| 1 | **100%** |
| 2 | **75% or 80%** ← not yet separated |
| 3 | **65% or 60%** ← paired with the above |
| 4+ | ❓ **unknown** |

### Evidence — 3/3 exact

| Combo | Listed sum | Predicted | ✅ Measured |
|---|---|---|---|
| `3B` → `6KA` (24,14,20) | 58 | **47** | **47** |
| `3B` → `6BB` (24,18,17) | 59 | **48** | **48** |
| `3B` → `3B+KK` (24,22,27) | 73 | **57** | **57** |

**Both candidate pairs predict all three exactly.** A brute-force search over
every `(M2, M3)` from 60–90% / 50–85% returned **34 fitting pairs**; `100/75/65`
and `100/80/60` are the only *round* ones.

> **Why they can't be separated yet:** in all three combos the errors **cancel.**
> For `6KA`: hit2 `14` → 10 (75%) vs 11 (80%), **+1**. Hit3 `20` → 13 (65%) vs
> 12 (60%), **−1**. Net zero. The same accident holds for the other two.
> **Every combo tested so far was structurally blind to the difference.**

### ⭐ The experiment that separates them — Q31

Use a **TWO-hit** combo. With no third hit, nothing cancels.

| Test | `100/75/65` says | `100/80/60` says |
|---|---|---|
| ⭐ **`3B` → `3K`** *(i14, MID, 14)* | **34** | **35** |
| ⭐ **`3B` → `66K`** *(i14, MID, 18)* | **37** | **38** |
| `3B` → `22A+B` *(i24, MID, 30)* | **46** | **48** ← 2 apart, most robust |

**Also confirm hit 1 is unscaled:** a raw `3B` on its own must read exactly **24**.

> Prefer **mids** (`3K`, `66K`, `22A+B`). `K`/`6A`/`4B`/`k6` are **highs**.

---

## 1b. Dustloop System Data (2026-10-14) — 📚 community, compared to my data

Source: `https://www.dustloop.com/w/User:Cyllene.!/SCVI/System_Data` — a **user page, self-described as "may be wildly inaccurate"**, data collected mainly with **Azwel**.
The author writes that combo scaling is *"extremely convoluted and not yet understood"*. They only verify hit 1 → hit 2.

| Claim (📚) | vs my data |
|---|---|
| Simple table: hit N scaled by **0.75^(N-1)** (100 / 75 / 56.25 / 42.19…) | ❌ **Fits 0/3** of my measured 3-hit combos (predicts 45–46 / 46–48 / 55–56 vs ✅ 47/48/57), under every rounding variant tested. Treat it as illustrative only, as the author does |
| Hitting an **airborne** opponent → next hit **75%**; airborne hits **+~2%** | Consistent with my hit-2 = 75% candidate. Doesn't decide it |
| Combo UI: **each hit rounded down, total rounded to nearest** | ⚠️ If true, my "floor every hit then sum" model may be wrong. **Q31 now tests this too** |
| Some moves carry **built-in string scaling** (Azwel `3B`: other moves 50%, own string 66%) | Character-specific. **Not** evidence about Xianghua's `3B` |
| STN / STN-UKD can **apply** scaling; scaling may persist across a dropped combo; wall hits scale oddly | Contradicts nothing measured. Undermines treating "knockdown = reset" as a rule (§2) |
| **Lethal Hit** ignores combo scaling and CH multipliers. A 2nd LH in the same combo = 75% | Fits `PXS K` LH behaving > listed |
| Counter multipliers: **Attack counter +20%**, back-run counter +20%, side-run counter +5–10% (page is inconsistent), **air attack counter ~+45%**, impact/stun counter 0% | Replaces my "punish counter ~+20%" guess |
| GI hitstun applies extra scaling; **auto-GI (aGI) does not** | Refines §2 |
| Guts: weak −30/−35/−40%; medium, strong & throws −5/−10/−20% | ✅ Matches §3 (independent second source) |
| HP = 240.1 (float); chip can't K.O. | Matches |

### Q31 — three hypotheses, one test

| `3B` → X | 75% + floor (mine) | 75% + round-total (Dustloop UI rule) | 80% |
|---|---|---|---|
| `3K` (14) | 34 | 35 | 35 |
| `66K` (18) | 37 | 38 | 38 |
| ⭐ **`22A+B` (30)** | **46** | **47** | **48** |

⭐ **`3B`→`22A+B` alone separates all three.** Run it first.

---

## 1c. Ivy LH routes — ✅ lab 2026-10-17 (cumulative counter readings)

Raw readings as reported. Listed = 📊 `Ivy/framedata.md`. "Added" = difference between consecutive readings.

### `AA` LH > `6B[A]` > `SE [K]` > `SE B×3`
| Step | ✅ Reading | Added | Listed for that step | Added ÷ listed |
|---|---|---|---|---|
| `AA` LH | 21 | 21 | 18 (2nd hit; `AA` = 8,18) | 117% |
| `> 6B` | 36 | 15 | 14 | **107%** |
| `> 6B[A]` (2nd hit of `6B(A)`) | 55 | 19 | 26 | 73% |
| `> SE [K]` | 67 | 12 | 18 | 67% |
| `> SE B` | 70 | 3 | ❓ no per-hit row (`SE BBB` = 36 total) | — |
| `> SE B×2` | 73 | 3 | ❓ | — |
| `> SE B×3` | 78 | 5 | ❓ | `SE BBB` 11 of 36 = 31% |

📚 Sheet: `SE B×5` ender = 85.

### `66[A]` LH > `9B+K` > `4A` > `4B8` > `2A+BB`
| Step | ✅ Reading | Added | Listed | Added ÷ listed |
|---|---|---|---|---|
| `66[A]` LH | 24 | 24 | ❓ `66(A)` = 44 total, split unknown | — |
| `> 9B+K` | 47 | 23 | 26 (2 hits, split unknown) | **88%** |
| `> 4A` | 56 | 9 | 20 | 45% |
| `> 4B8` | 78 | 22 | 45 (12 hits) | 49% |
| `> 2A+B` | 84 | 6 | 22 | 27% |
| `> 2A+BB` | **90, sometimes 91** | 6–7 | 18 | 33–39% |

### What this settles
- ❌ **The §1 model can't be applied to these routes.** It says hit 2 gets 75% or 80%. Here, the move right after the LH gets **107%** (`6B`) and **88%** (`9B+K`). Either an LH opener changes the scaling for the following hits, or a launched opponent takes extra damage (📚 Dustloop: air-attack counter ~+45%), or something else. **Can't tell which from this data.**
- ⚠️ **Not the same situation as §1.** §1 was fitted to non-LH `3B` openers with single-hit follow-ups. Do not pool these numbers with it.
- ❌ **Can't refit by hit number.** `9B+K` (2 hits), `4B8` (12) and `SE B×3` have no per-hit damage in the data, so the hit count at each step is unknown.
- ⚠️ **Same inputs gave 90 or 91.** Damage is not fully repeatable. Unexplained; candidates: a hit of `4B8` dropping, or the total being rounded from fractions (📚 Dustloop UI rule). The 78 after `4B8` was not compared between runs.
- ✅ **`AA` LH = 2nd hit only, boosted.** ✅ 2026-10-17: in every run the 1st `A` **whiffed completely**. (If the 1st `A` hits, the 2nd is **not** an LH and the route isn't possible.) So 21 vs a listed 18 = LH bonus **≈ +17%** (+15–22% depending on rounding). The `66[A]` 24 can't be decomposed (unknown split).
- **Q31 is still open.** None of this separates 75/65 from 80/60.

### My theories (2026-10-17) — ❓ untested

| Theory | Fits | Against | Test |
|---|---|---|---|
| **T1. Hidden fractional damage.** Training mode tops the dummy's HP back up but keeps a leftover fraction unless the game state is reset, so the same combo reads ±1 between attempts | 90 vs 91 on identical inputs. 📚 Dustloop: HP is a float (240.1); each hit rounded down, total rounded to nearest | Only matters if the counter is computed from HP lost. If it sums per-hit values, leftover HP changes nothing | 10 runs **with a full reset** between each, 10 **without**. Spread only in the no-reset set → T1 |
| **T2. Scaling per move, not per hit.** Every hit of one move shares one multiplier | `SE B×3` hits (3, 3, 5) look like one heavily scaled block. Leaves `9B+K` (88%) to an LH effect, as you said | ⚠️ **`6B(A)` contradicts it as measured:** its 1st hit added 15 (107%), its 2nd added 19 of 26 (73%). Same move, very different rates. Possible escapes: `6B` alone and `6B[A]` were separate attempts (±1 noise can't cover the gap), or the 2nd hit's listed 26 is wrong | Read `AA` LH > `6B[A]` in **one** run, noting the counter after each hit if visible. Then check a non-LH `6B[A]` alone: does it read 40? |

### Tests that would decompose it (→ Q68)
1. ~~`AA` with both hits LH~~ — impossible (1st hit landing cancels the LH).
2. `66(A)` **non-LH**, close, both hits: reveals the 44 split.
3. The same `6B` follow-up off a **non-LH** launch (e.g. `3B > 6B` if it connects): compare with the +15 here. Separates "LH boosts what follows" from "airborne bonus".
4. T1 reset vs no-reset runs (above).
5. T2 `6B[A]` checks (above).

---

## 1d. Sophitia `66B > 22BAK` — ✅ lab 2026-11-26 (cumulative counter readings)

Raw readings as reported, building the string up one hit at a time. Listed = 📊 `Sophitia/framedata.md` (`66B` 26 · `22B` 20 · `22BAK` 20,7,20).

| Step | ✅ Alone | Added | ✅ After `66B` (26) | Added | Added after `66B` ÷ added alone | ÷ listed |
|---|---|---|---|---|---|---|
| `22B` | 22 | 22 | 41 | 15 | **0.68** | 75% |
| `22BA` | 28 | 6 | 47 | 6 | **~1.0** | 86% |
| `22BAK` | **50** | 22 | **64** | 17 | **0.77** | 85% |
| whole `22BAK` | 50 | — | — | 38 | **0.76** | 81% |

✅ **Q103 partly answered:** `66B > 22BAK` connects fully for **64** (vs 📚 `66B > WR B+K > 22BAK` 78, BNB `66B > TAS B > 44B` 68).

### What this settles
- ❌ **Hypothesis "one scaling step per move" (e.g. one −15% for the whole `22BAK`) doesn't fit.** The three hits of one move scale by **0.68 / ~1.0 / 0.77**. One shared factor would give the same ratio for all three.
- ❌ **Scaling isn't monotonic here.** The later hit (`K`, 0.77) is scaled *less* than the earlier one (`B`, 0.68), and `A` is barely scaled at all.
- ❌ **Rounding can't rescue it.** Allowing ±1 on every rounded total, `A` adds ≥ ~5; a 0.68–0.77 factor predicts ~4–5 at most, and the real gap is between `B` and `K`.
- ❌ **The §1 hit-number model doesn't fit either** (on listed values): hit 2 `B` = 15 of 20 = **75%** ✓ matches the 75% candidate, but hit 3 `A` 7 → 6 and hit 4 `K` 20 → 17 are far above 65%/60%.
- ⚠️ **Alone readings disagree with the listed values:** `22B` reads 22 (listed 20), `22BAK` reads 22/6/22 (listed 20/7/20). Either the listing is off, or something (counter hit?) boosted the alone runs. `22BA` is also listed inconsistently (10,7 vs 20,7). Worth re-reading `22B` alone on a confirmed normal hit.

### Hypotheses (2026-11-26) — ❓ untested

| Hypothesis | Fits | Against | Test |
|---|---|---|---|
| **H1. Per-hit minimum-damage floor.** Each hit keeps at least a share of its raw value; small hits like `A` (7) sit on the floor and barely scale | `A` unscaled while `B`/`K` scale | `K` (0.77) vs `B` (0.68) still unexplained | `66B > 66B > 22BAK` impossible; use a longer combo ending in `22BAK` — if `A` stays +6 while `B`/`K` drop further → H1 |
| **H2. `22BAK` already scales itself when done alone**, so the "alone" numbers aren't raw | Explains odd ratios without new rules | Alone readings are *above* listed, not below | ❌ Can't isolate `A`/`K` (not standalone moves) |
| **H3. Scaling is capped** (stops falling after N hits / some %) | `K` (hit 4) less scaled than `B` (hit 2) would fit a cap reached early | Needs a long combo | 5+ move combo: does the added ÷ listed ratio level off? |
| **H4. Something partway through the string resets/changes scaling** (e.g. `K` treated as a new move) | `K` recovers to 0.77 | Least likely; no mechanism known | — |

### Cross-check with §1 / §1c (2026-11-26)
- **Cap (H3) unlikely as the explanation.** Ivy §1c ratios keep falling to ~30–50% by the 4th–6th move, so any cap is ≤ ~30% and can't explain `K` keeping 77–85% on hit 4. (§1c openers are LH — not a clean comparison.)
- **Per-move scaling was never excluded by §1.** One factor on the follow-up *move's total*, floored, fits all three Xianghua combos exactly at **68.6–69.3%** (refit 2026-11-26), just like per-hit 75/65 does. But Sophitia's `22BAK` scales at 76–81%, not 69%.
- **Per-hit (§1) fits Sophitia's hit 2 only:** `22B` 75% of listed ✓; hits 3–4 at 85–86% ✗ (model says 60–65%).

### ⭐ Working theory — scaling is set by the starter (2026-11-26) ❓
Each starter/launcher carries its own scaling rate, then it decays per move, with situational modifiers on top (LH exempt, airborne/counter bonuses). This would explain the "case-by-case" feel.
- 📚 Dustloop: Azwel `3B` has built-in scaling (other moves 50%, own string 66%).
- 📚 Sophitia sheet, same ender `TAS B > 44B` (listed 35 + 30 = 65) after three starters:

| Starter (listed) | 📚 Total | Ender added | ÷ 65 |
|---|---|---|---|
| `3B` (22) | 59 | 37 | **57%** |
| `66B` (26) | 68 | 42 | **65%** |
| `66K` (16) | 59 | 43 | **66%** |

`3B` scales the same ender harder — fits "starter sets the rate". Xianghua's §1 starter was also `3B` (69%); Sophitia `66B > 22BAK` 76–81%.
- ⭐ **Test:** measure `3B` / `66B` / `66K > TAS B > 44B` myself, reading the counter after each move. Same ender, three starters: if the ender's added damage differs by starter → starter-dependent scaling.

### Tests (→ Q103) — ✅ closed 2026-11-26: superseded by §1e; lab combo damage directly instead
1. ~~Raw damage of `A` / `K` alone~~ — impossible (only exist inside the string).
2. ~~`66B > 66B > 22BAK`~~ — impossible.
3. ⭐ Check whether training mode shows **per-hit** damage, so the added values aren't differences of rounded totals.
4. ⭐ **Cap test:** a 5+ move combo; read the counter after each move and look for the per-move ratio levelling off.

## 1e. Game code leads (2026-11-26) — 📚 [SC6ModdingDocs](https://github.com/FottenSC/SC6ModdingDocs)

Details and addresses: `99-data-sources.md` → SC6ModdingDocs.
- **Base damage is per move cell, not per hit.** The game reads one `nBaseDamage` per move segment. A per-move rule (one factor for a whole follow-up, ~69% for Xianghua §1) is plausible at the code level.
- **A cap likely exists.** The per-hit damage event has an `is_limited` flag ("combo-scaling cap reached"). Doesn't rescue H3 for `22BAK` (§1d cross-check), but means long combos should level off somewhere.
- **The game knows per-hit damage** (`FLuxDamageInfo.damage`). Reading it would remove the rounding noise in every table above.
- ⭐ **Next:** decompile only `LuxBattle_ApplyDamageFromPendingHit @ 0x1402FF620` (Ghidra headless, one function). Look for: what sets the multiplier (starter? hit count? move count?), the cap value, LH / counter / airborne terms, rounding. Then re-check §1, §1c, §1d against it.

### ✅ Decompiled 2026-11-26 (Ghidra 12.2 headless, no auto-analysis; output deleted afterwards)
Per hit, on the **defender**: `damage = base × M`, where

```
acc  = max(0.1, acc_prev + pending)          # chara+0x3F8, reset to 1.0 at combo start
M    = Guts(HP) × acc × T[n-1] × extras       # T clamps at index 19
T    = 1.0, 0.8, 0.7, 0.6, 0.5, 0.5, 0.5 …    # @0x143E848C0, 20 floats
```
- **`T` is the hit/step table** (n = defender `short @ +0x1B3E`). **Cap = 0.5 from step 5 on** → H3 is real, but at 50%.
  - ❓ **Not found: what `n` counts** (hits? moves?). Only 3 reads of `+0x1B3E` in the exe; the writer uses another addressing form. This is the one fact that decides T2 (per move).
- **`acc` = running per-move scaling.** Each move cell carries its own value (`cell short +0x40` ÷ 100; the docs' `FLuxMoveBankCell`). It's stored as *pending* and **added on the next hit**, never on the move's own hit. → **"The starter sets the rate" is literally how it works**: the starter's value scales everything after it. Floor 0.1. Extra pending slots (`+0x40C/+0x410`, under some state flag) exist.
  - Values live in each character's move data (pak bytecode), not in the exe → can't list per move without a move-data dumper.
- **Guts**: `HP ratio` thresholds (0.1 / … ) → per §3. A second skill/equipment reduction (Creation/Libra only) applies after.
- **Extras**: ×1.2 when one side's state `+0x3558` = 1 and the other's = 2 (likely **counter hit** — matches 📚 Dustloop +20%); another ×1.2 on a state match; a random % "critical" (Libra/Creation skills, `is_critical`); ×4.0 under a global flag (mode/debug).
- **No rounding in this step**: damage and HP are floats → readouts are rounded totals of fractional damage. **Explains the 90-vs-91 spread (§1c T1)** and why "added" values are ±1.

**Fit check** (assume `n` counts hits, no counter hit):
- §1d `66B > 22B`: `T[1]` = 0.8 → `acc` ≈ 0.94 ⇒ `66B` scaling value ≈ −6. Hits 3–4 (`A` 0.86, `K` 0.85 of listed) are **above** `T[2]` 0.7 / `T[3]` 0.6 → per-hit `n` would need `acc` > 1. That suggests **`n` counts moves** (all of `22BAK` at `T[1]` 0.8, `acc` ≈ 0.94–1.06), or listed per-hit values are off (alone readings disagree, §1d).
- §1 Xianghua: one factor ~69% for the 2nd move = `T[1]` 0.8 × `acc` ≈ 0.86 ⇒ `3B` scaling value ≈ −14. Consistent with per-move.
- Ivy §1c (LH): falls to ~30–50% by moves 4–6 = 0.5–0.6 × `acc` ✓.
- 🎯 **Working rule:** 2nd move ×0.8, 3rd ×0.7, 4th ×0.6, 5th+ ×0.5, all × the starter's own factor (≈0.85–0.95). ❓ lab-check with the Q103 starter test.

---

## 2. Things that BREAK the model

| Effect | What it does |
|---|---|
| **Knockdown pause** | ❓ `66B[B]`→`6BB` measured **72** ✅. The "scaling resets" explanation is **my inference, not established**. Dustloop says STN can *apply* scaling |
| **Lethal Hit** | Deals **more than listed**. `PXS K` lists 16 but behaves as ~20 (+~30%) |
| **Counter hit** | Uses the `counter` column, not `damage` |
| **Counter hits** | 📚 Attack counter +20%, air attack counter ~+45% (§1b) |
| **Post-GI combos** | Explicitly scaled **harder** (wiki-confirmed) |
| **Walls** | Change which hits *connect*. `3B+KK` went **51 → 64** near a wall |
| **Guts** | See below |

---

## 3. Guts — ✅ wiki-documented, exact

Damage **reduction** when the *defender* is at low health. **Everyone has 240 HP.**

| Defender HP | vs **Lights** | vs **Mediums / Heavies / Throws / CE** |
|---|---|---|
| 30% (72hp) | **−30%** | −5% |
| 20% (48hp) | **−35%** | −10% |
| 10% (24hp) | **−40%** | **−20%** |

> ⭐ **Lights are gutted brutally (−40%), mediums/heavies barely (−20%).**
> **Finish rounds with mediums and heavies.** A light-damage poke string loses
> nearly half its value at the exact moment it would close a round.
> ⚠️ Chip damage ignores guts **and cannot kill.**
> ⚠️ **Lab dummies at full health show NO guts** — measurements are unscaled by it.

---

## 4. Move Level — ✅ wiki-documented

Not in the frame data. **Inferred from listed damage:**

| Level | Damage |
|---|---|
| **Light** | **0–21** |
| **Medium** | **22–34** |
| **Heavy** | **35+** |

*"These rules are often broken"* — a heuristic, not a law.

**Move level controls:**
- **Clashes** when two weapon attacks meet
- **GI advantage:** light GI'd → **+28** (they fall) · medium → **+16** · heavy → more
- **Meter gain** on hit
- **Guard crush:** heavies always can, some mediums can, **lights never**
- Some **Lethal Hit conditions**
- **Guts scaling** (above)

> ⚠️ **A GI against a LIGHT attack is +28 and knocks them down.** That is a far
> bigger reward than GI-ing a heavy. Cheap jabs are the best GI targets.

---

## 5. Quick reference — Xianghua enders off `3B` (24)

| Ender | Listed | ✅ Real |
|---|---|---|
| `3B+KK` (22,27) | 73 | **57** |
| `6BB` (18,17) | 59 | **48** |
| `6KA` (14,20) | 58 | **47** |

**Rule of thumb: a 3-hit combo lands at ~78–80% of the listed sum.**
Use that to triage routes, then lab only the ones that look close.

