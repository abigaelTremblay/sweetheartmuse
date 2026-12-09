# Practice Queue

**Open this before sitting down.** Top section = what to actually do today.

---

# ⭐ NEXT SESSION — mixup loops vs Nightmare

> 📖 **Full detail, move tables and reasoning: `Xianghua/mixup-loops.md`**
> Open that file alongside this one. Below is only the running order.

**Dummy = Nightmare.** Her jab is **i16**, fastest strike `3K` **i14**,
so **−13 or better is safe vs her standing strikes only** 📊 — a benchmark, NOT a blanket rule (ignores throws, GI, RE, and special responses).

| Block | Do | Detail |
|---|---|---|
| **A** | Verify the lows are guaranteed *(dummy on **stand guard**)* | `Xianghua/mixup-loops.md` §1, §8 |
| **B** ⚠️ | **Q37 — string `impact`: first hit or branch hit?** | `Xianghua/mixup-loops.md` §10 |
| **C** | Run the 4-opener rotation | `Xianghua/mixup-loops.md` §10 |
| **D** | Nightmare-specific safety checks | `Xianghua/mixup-loops.md` §9 · `04-matchups.md` |
| ~~**E**~~ | ~~Q31 damage scaling~~ → closed 2026-11-26, see ✅ ANSWERED | `08-damage-model.md` §1e |

### Order and checkboxes

**A — are the lows guaranteed?** *(set her to `3K`, i14)*
- [ ] **Q33** `BBK` — block `BB`, does the `K` still land?
- [ ] **Q34** `66ABB` — block `66AB` (−8), does the low connect?
- [ ] **Q35** `6AA` — confirm the observed behaviour isn't a fluke
- [ ] **Q36** ⚠️ **Does `BB` at +4 beat her i16 jab?** ← **test early, it's the premise**

**B — ⚠️ do this before C**
- [ ] **Q37** Frame display on. Input `BBK`, read **hit 1's** startup.
      **14** → my effective-startup math holds.
      **20** → every branch number I've quoted is the *branch's* startup and **all of it needs redoing.**

**C — the rotation** *(`Xianghua/mixup-loops.md` §10 has the table)*
- [ ] ⭐ **`66AB`** first — new, best branches, dash opener
- [ ] **`6BA`** second — free, `6BB` is already a habit, same first hit
- [ ] Chain the two loopers at +4: `BBK` → `66ABB` → `BBK`…
- [ ] `aK` only if time — **slide input**
- [ ] **Q38** does `66ABA` (KND) confirm from `66AB` on hit?
- [ ] **Q39** does `44KK` (−6 / +6) work as a 5th opener?

**D — Nightmare**
- [ ] `66ABB` and `4BB` (both −12) go unpunished?
- [ ] `aKB` (−14) **does** get punished by `3K`? ← the boundary
- [ ] **Q40** crouch block vs her `236A+G` (i12 command throw). 📚 Dustloop: it is a **Mid throw, unbreakable** → crouch block is predicted to **lose**. Test before trusting.
- [ ] ⚠️ Practice **not** mashing after her `agA`/`abA` (**+2 on block**)

**E — if time**
- ~~**Q31** Damage scaling~~ — closed 2026-11-26 (game code, `08-damage-model.md` §1e). Lab combo damage directly instead.

# 🆕 2B — first lab (no lab time yet)

> 📖 Trees + reasoning: `2B/gameplan.md` · data + ⚑ flags: `2B/framedata.md`. Frame display ON, dummy = record a jab (i12–i14).

- [ ] **Q41** Which ⚑F6 candidates actually END crouched? `1A` · `BA` · `FC A` · `3AA` · `(A)` · `2bA` · `3B+K` · `22AB` → then try `WR K` / `WR A` / `FC B+K`
- [ ] **Q42** Best punish at −12 (`A` / `2A` / `K` i12 vs `3B` i20)
- [ ] **Q43** After `66B6` (+2) and `AAA6` (+6): which AGS options beat a recorded jab? (`AGS KK` i16, `AGS AA` i14, throws i18)
- [ ] **Q44** `AGS BB` (i28 low → AL): reactable? what happens on block (`-6 KND` is odd)?
- [ ] **Q45** Input checks: `[4]B+K` (wiki `(4)`) · `3(K)` partial vs full hold · `6BB6` on-hit value (`16G`)
- [ ] **Q46** Any ANG route safe on block? (`(K)` is −16)
- [ ] **Q47** How many AP until `4K` is a Lethal Hit?
- [ ] **Q48** `AAA6` is all highs: can they duck mid-string before the +6?
- [ ] Combos: `3B, AL AAK` · `3(B), AL B+K, AL AAB` · `44(B)6, AGS BA` → **read the counter**, record ✅ values in `2B/gameplan.md`

# 🆕 Azwel — first lab (lab notes 2026-11-20)

> 📖 Trees + 3-session plan: `Azwel/gameplan.md` · data + ⚑ flags: `Azwel/framedata.md`. Frame display ON. **Check the weapon mode before each rep.**
> ✅ 2026-11-20: 50/50s (`9A`/`9B`, `ToW B+K`/`3B`), BoB loops, projectile ranges, "stupidly good" moves → [Lab notes](Azwel/gameplan.md#lab-notes--2026-11-20). `AAA`/`BBB`/`6A+B`/grabs → Almighty ✅ (part of Q49).
> ⚑ `ToW B+K` and `ToW A+B` are missing from the wiki snapshot — read their frames in game.

- [ ] **Q49** Mode tracking: round start = Unformed? Almighty after a throw lasts **one move**? Counter-hit during startup = no weapon? Does listed `i` = in-mode?
- [ ] **Q50** +8f off-mode: `AB` from Axe vs from Sword against a recorded −10. Does `FC 2A+B` (Strategy table) = `FC A+B`?
- [ ] **Q51** Which ⚑F6 rows END crouched (`2A` `TC[8-RC]`, `4A+B`, `6BB`, `9B`) → then `FC 1B` / `FC A+B` / `WR B`
- [ ] **Q52** `22B`→`22BK` on block (wiki +12, Reddit 2020 +6 → read the frame display): what beats a recorded jab from BoB? And does sidestep-crouch-block beat ToW/CoE as the wiki says?
- [ ] **Q53** `6B+K` (L) vs `3B` (M) vs a random-guard dummy. React to `ToW B` (i28) vs `ToW 6K` (i24) myself?
- [ ] **Q54** `2A`→`2AK` hit-confirm (9f window) — can I actually do it?
- [ ] **Q55** `FC 1B` after blocking a low: launch every time?
- [ ] Combos: `AB` BnB · `22B, BoB AAA` · `66B, 6BB` → **read the counter**, record ✅ in `Azwel/gameplan.md`

# 🆕 Nightmare (as player) — first lab (2026-11-20)

> 📖 [gameplan](Nightmare/gameplan.md) · 📚 [sheet](Nightmare/community-guides.md) · defensive side: [counter-matchup](Nightmare/counter-matchup.md). Everything ❓.

- [ ] **Q85** Fast-and-safe poke rhythm up close: `3K` / `agA` / `A` / `(A)` → [gameplan](Nightmare/gameplan.md#4-stuck-in-melee-struggle-out)
- [ ] **Q86** Whiff-punish launchers: `3B > 2B` (57) and `66B > 2A+B` (56) → [gameplan](Nightmare/gameplan.md#1-neutral-sit-at-sword-range-and-punish-whiffs)
- [ ] **Q87** NTC loop: take it (`66B > 2A+B`) vs spend it (`66B > ntc gs A+B > 66B`, 83) → [tree](Nightmare/gameplan.md#follow-up-tree--take-ntc-or-spend-it)
- [ ] **Q88** Punishes: `236A+G` at i12 — unbreakable? lands on −12/−13? · ducked high: `WR B` vs `FC 3B > 66A+B > iagA` (109) → [payoff tree](Nightmare/gameplan.md#payoff-tree)
- [ ] **Q89** Armor reads: `6K` vs jabs; Devastating Vengeance `> 66B` (53) · `4A` break-attack payoff `> 236A+G` 96 vs `> 4KK` 80 → [gameplan](Nightmare/gameplan.md#2-armor-through-their-pressure-read-not-reaction)
- [ ] **Q90** Stances: GS mixup off `66B6`; NSS `K` counter-hit bait · settle ⚑ `NSS K` −10/−14, `NSS (A)` −4/−20, `1A6` −12/0, `GS b6` −9/+8, `66a6`/`66K6` → [GS](Nightmare/gameplan.md#gs--grim-stride--adept) · [⚑ table](Nightmare/community-guides.md#vs-my-notes--framedata-2026-11-20)

# 🆕 Sophitia — first lab (started 2026-11-27)

> 📖 [gameplan](Sophitia/gameplan.md) · 📚 [Encyclopedia digest](Sophitia/community-guides.md) · data + ⚑: [framedata](Sophitia/framedata.md). Everything ❓.

- [ ] **Q91** AS/TAS inputs: `236` / `236236` / `2366`, cancel with `1_2_3G`, from crouch and from block → [stances](Sophitia/gameplan.md#stances--entries--method--when-the-data-doesnt-say)
- [ ] **Q92** BnB: `3B` / `66B` / `66K` `> TAS B > 44B` (59/68/59); wall `66B w! 6B+K w! 6BA > 2BK > TAS B` (108) → [combos](Sophitia/gameplan.md#combos). ✅ 2026-11-27: `66B > TAS B > 44B` 68 / `> 4B` 62; `3B`/`66K` versions still hard. Wall route ❓
- [ ] **Q93** Punish ladder: `KK`/`AA` −12 · `AS B` −14 · `TAS B` −18 · `3B` −20; and `AS B:4_B` after a blocked low → [ladder](Sophitia/gameplan.md#3-punish-ladder-theyre-at--n)
- [ ] **Q94** Close range: front / side (70) / `66A+G` throws; `6K` after plus frames (`TAS K`, `44kK` +4, `4K` hit +8) vs a recorded jab → [chart](Sophitia/gameplan.md#after-plus-frames--anti-mash-chart)
- [ ] **Q95** Defense: `4A+B` / `4K` tech-crouch vs i12 jabs; `6A+B` auto-GI vs mids (and vs `2A` ⚑) → [defense](Sophitia/gameplan.md#4-defense-duck-step-impact)
- [ ] **Q103** Easier `66B` combo? Compare `66B > 22BAK` (✅ 2026-11-26: connects, **64**) vs `66B > WR B+K > 22BAK` (📚 78) vs BNB `66B > TAS B > 44B` (📚 68). Pick the one I land every time. ~~Scaling follow-ups~~ closed 2026-11-26 (§1e) → [combos](Sophitia/gameplan.md#combos) · [§1d](08-damage-model.md#1d-sophitia-66b--22bak--lab-2026-11-26-cumulative-counter-readings)
- [ ] **Q104** Meter: land `SA > 1K` enders (`66B > WR B+K > TAS B > SA` 77, `44B > TAS B > SA > 1K` 83); check SA on block (0 vs +4 ⚑); then run SC pressure (`SC 4AB`, `SC BBB`, `SC 236A+B`). Compare with CE spots (`4(A) > CE` 98, `A+B` LH `> CE` 102) → [meter](Sophitia/gameplan.md#meter--where-the-bar-goes-2026-11-26-)
- [ ] **Q96** LH: `A+B` breaking GI/RE `> AS AA` (74); ~~Heaven's Arch LH count (4+ vs 5 GIs ⚑)~~ ✅ 4 GIs (2026-11-27); `3A` −14 punishable at max range? → [LH tree](Sophitia/gameplan.md#lh-follow-up-tree)
- [ ] **Q105** Sophitia lab leftovers (2026-11-27): `TAS B` timing after `2BK` LH (slowdown) · `A+G(2) > SA > 1K` (`3K` failed) · `6A+B` aGI `> 6BA > 2BK` (failed from neutral, untested after aGI) · `AS:B` double-JF routes (61 / 56) → [corrections](Sophitia/gameplan.md#corrections-log)

# 🆕 Setsuka — first lab (no lab time yet)

> 📖 [gameplan](Setsuka/gameplan.md) · 📚 [Guide + Cheat Sheet digest](Setsuka/community-guides.md) · data + ⚑: [framedata](Setsuka/framedata.md). Everything ❓.

- [ ] **Q97** `236`/`214` instant inputs: `214K`, `2143aB`, `2362aB` from standing vs the "easy" inputs → [branch nodes](Setsuka/gameplan.md#branch-nodes-2-children-)
- [ ] **Q98** Punish by speed: `214K` i12 · `2143aB` i14 · `22aB` i16 (LH) · `[6]B` i18 · `4BB`/`3B` i20 → [payoff tree](Setsuka/gameplan.md#payoff-tree)
- [ ] **Q99** Rising Crescent routes: NH `2143aB` or `bA > 2362aB`; CH `2143BB > 2362aB > 2362aB` → [tree](Setsuka/gameplan.md#rising-crescent-follow-up-tree-6b--33b--236b)
- [ ] **Q100** SKY charge timing per stage; SKY3 high/low/mid mixup (i8) → [SKY](Setsuka/gameplan.md#advantage--sky-mixup-choose-stage-then-height)
- [ ] **Q101** `66K` (+12 on hit) into WoH mid/low game → [WoH](Setsuka/gameplan.md#advantage--woh-mixup)
- [ ] **Q102** Lows: `1(K)` (−6, → SKY) vs `1B` (−12, CH stun; ⚑ height/CH launch); easy combos `3B`/`11B > 2143aB`, `236A+G` (throw!) `> 2362aB`; settle ⚑ `[4]B+K` −6 vs −10 → [lows](Setsuka/gameplan.md#lows--by-job--sl--special-low-a-standing-guard-blocks-it)
# ⚠️ THE TRAP I WAS FALLING INTO

**`2A` is `SL` — a SPECIAL LOW. A standing guard BLOCKS it.**
It was listed as my "chip low." It is **not a mixup tool** — it only hits people
who aren't blocking. Same for `FC 2A`, `BT 2A`, and `2B+K` (`SM`).

| | Stand guard | Crouch guard |
|---|---|---|
| true `L` | ⭐ **hits** | blocked |
| `M` | blocked | ⭐ **hits** |
| throw | ⭐ **pierces** | ❌ **whiffs** |
| `H` / `SL` / `SM` | blocked | whiffs/blocked |

⚠️ **Crouch block ducked the standing throws I tested** (Q19/Q40). Low throws and command throws are **not checked** — don't assume total immunity.

---

# ✅ ALREADY DRILLED (keep warm, not the bottleneck)

| | Status |
|---|---|
| Throw breaking · crouching under grabs · Step Guard · ukemi | ✅ 2026-09-29 |
| `BB(B)` → SXS — **the** stance entry (beats i10, grabs through i14) | ✅ |
| `A(A)` → SXS — weaker, arrives too early vs RE | ✅ |
| `66BB` ⇄ `66B[B]` as a **mixup**, not an upgrade | ✅ |

## Damage — ✅ RE-MEASURED (old totals were ~20% high)

| Route | ✅ Real |
|---|---|
| `3B` → **`3B+KK`** | **57** ⭐ best raw ender |
| `3B` → `6BB` | 48 |
| `3B` → `6KA` | 47 |
| `6B2` → whiff → `PXS K` → `3B` → `6KA` | **76** ⭐ |
| `66B[B]` → `6BB` | **72** |
| **RE punish: `BB(B)` → `SXS A+B` (LH) → `3B` → `6BB`** | **88** ⭐⭐ |

---
# GAMEPLAN ✅ (working — don't break these)

| Phase | Tool |
|---|---|
| **Neutral poke** | `6AA` (H,L) and `3AK` (L,H, -2, KND) |
| **Safe advance** | `66B` (-2) → confirm into `66BB` / `66B[B]` / `AA` |
| **Gap close** | `66K` (i14) |
| **Pressure → stance** | `9KK2` (-5, STN) → PXS |
| **Whiff punish** ⭐ | `6B2` → `PXS K` → `3B` → `6KA` = **76** |
| **Out-of-guard** | `AA` (safe) / `k6` (sure & hard, KND) → `6BB` oki |
| **Oki vs backward ukemi** | **Run in and GRAB** — strikes get blocked |
| **Oki vs side roll** | `1A` — `[LH]` on side-rolling opponents |
| **RE punish** ⭐⭐ | `BB(B)` → `SXS A+B` (LH) → `3B` → `6BB` = **88** |
| **Launcher ender** | `3B+KK` (**57**) default · `6BB` (48) for oki · `6KA` (47) at range |
| **`66B` pressure** | `66BB` mostly → `66B[B]` to crack the block → hit = **`6BB` for 72** |
| **Wakeup** | `G` → `RE` · `G` → `6G` GI (read) · vary — *ordering is coach inference, not a ranking I made* |

---

# ❓ OPEN QUESTIONS

## Tier 1 — will change what I press

| # | Question | Why |
|---|---|---|
| **37** | ⚠️⚠️ **Is a string's `impact` the FIRST hit or the BRANCH hit?** `BB`=i14 but `BBK`=i20 | **Invalidates my effective-startup math if it's the branch.** Every mixup timing claim rests on this |
| **36** | **Does `BB` at +4 beat Nightmare's i16 jab?** | **The whole loop premise.** If this fails, the pressure game doesn't exist |
| **34** | **Same for `66ABB`** after a blocked `66AB` (-8) | `66AB` is the #1 new addition. 📚 `66ABA` "safe vs most, can GC"; `66AB` "recovers FC" |
| ~~**31**~~ | ~~Separate the two damage-scaling models~~ | → ✅ ANSWERED (2026-11-26, §1e) |
| ~~**32**~~ | ~~What is the hit-4 multiplier?~~ | → ✅ ANSWERED (2026-11-26, §1e) |
| **25** | ⭐ **NEW: why does `BB(B)` beat buttons that `A(A)` only trades with?** | Both list +4. `BB(B)` behaves ~1f better. *(No longer "the only RE-punish entry" — `A(A)` works vs early release, Q57)* |
| **26** | ⭐ **NEW: `PXS A+B` timed on the guard→swing transition** | Confirmed working off `A(A)` → `2 ~ PXS`. **Drill the timing** — this is a reaction window, not a prediction |
| **11** | `3A2`/`6B2` low-profile vs **i14 MIDS** | Expected to lose. Confirm the boundary (Groh/Geralt/Zasalamel). 📚 PXS evades highs + **horizontal** mids + **thrust** vertical mids → non-thrust verticals should hit |
| **27** | **NEW: does `SXS B+K` GI actually catch mid horizontals?** | It's the **only** defensive option in SXS. Everything else is `2 ~ PXS`. 📚 Jacky15x: yes, "horizontals like `2A`" |
| **19** | Crouch block vs Astaroth's throws | ✅ Crouching under grabs drilled — **confirm vs `2A+G`/`1A+G` specifically**. 📚 Xia's own `2A+G`/`1A+GB+K` catch **only** crouchers → crouch throws exist that crouching won't beat |
| **56** | 📚 **`66B[B]` hit → crouch throw `2A+G`** (sheet: 92 vs `6BB` 72✅/70📚) | Breakable — is it worth the read? Also try `1A+GB+K`. [gameplan](Xianghua/gameplan.md) · [📚](Xianghua/community-guides.md) |

## Tier 2 — refines what I already do

| # | Question | Why |
|---|---|---|
| **38** | Does `66ABA` (KND) confirm from `66AB` on hit? | The mid half of the new node |
| **39** | Does `44KK` (L,M,M · -6 · +6) work as a slow self-covering string? | A 5th rotation opener |
| **40** | Does crouch block beat Nightmare's `236A+G` (i12 command throw)? | Extends the crouch-block-beats-throws rule to command throws |
| **35** | Is `6AA`'s low guaranteed after the high is blocked? | Observed working — confirm. 📚 "`6AA` guaranteed when `6A` connects **on CH**" → implies not otherwise | | ~~more `66B[B]` follow-ups?~~ | ✅ **Answered: no juggle exists.** ✅ `3B` hit the grounded opponent **without launching** (one test). ❓ Not proven: that **no** move lifts a grounded opponent, or that 72 is a ceiling. Treat it as a damage + oki reset for now. 📚 Crouch throw → Q56 |
| **58** | 📚 **`6K(A)` → BHH: vertical or horizontal aGI?** | Wiki row says vertical; BHH (wiki + 📚) is horizontal. Decides which aGI table row it belongs in |
| **59** | 📚 **`SXS 6K+G`** — mid taunt, +10 hit / 0 blk, gauge | I dismissed `SXS K+G` (high). 📚 says `6K+G` is the useful one |
| **60** | 📚 **`3B` ender by range** — sheet: `3B+KK` at **tip**, `66B+K` at **close** | Opposite of my "drops at max range". Test both ranges |
| **61** | 📚 **More FC routes:** `1A` (+4), `B+K` (Hou Lee, evades highs), `2K`, `WR A`, `66AB` | Confirm which end crouched (TC table method) |
| **62** | 📚 **`66K` oki** after `6KA` / `bK` / `214A+G` | Claimed safe and beats every wakeup option |
| **29** | **NEW: `WR KB` after a blocked `BBK`** | Pushback on block, fast startup. Probably still unsafe — **measure it** |
| **10** | Does `3AK` knockdown set up the `1A` side-roll LH? | Still open |
| **22** | `iWR` — from `2`+`G`, release and attack | Unlocks `FC 3KB` (+10, 66 dmg listed) |
| **30** | **NEW: `3B+KK` vs a wall, generally** | It jumped 51→64 in the `6B2` route. Wall proximity may reorder **every** ender |

## Tier 3 — new systems

| # | Question | Why |
|---|---|---|
| **21** | **Resist Impact** — find the input (📚 Dustloop: `6+B+G`, 60 gauge — confirm) | The **only** counter to `[BA]`/`[UA]`. GI and RE do not work |
| **8** | **`2B+K`** — standing gives the **no-damage pushback** version. How do I get the damaging one? | Same input, different move. Access condition unknown. 📚 Sheet calls the damaging hit **`2B+K QS`** (quake stun) |
| **17** | `66(A)+(B)` (-8/+6, → SXS) vs `66B` | Safe gap-close-into-stance |
| **23** | Forward ukemi fastest but gets chased | Now lower priority — `G`→`RE` is the answer |

## Ivy — revised 2026-10-15 ([gameplan](Ivy/gameplan.md) · 📚 [sheet](Ivy/community-guides.md))

| # | Question / drill |
|---|---|
| **7** | Does `66(A)` pushback make it safe? (-12 blk / **-4 on hit**) |
| **63** | CS entries 📚: `22(A)` LH from their back > `CS` (85) · `RE 2` win > `CS` (90). Easier than raw? |
| **64** | ✅ 2026-11-20: `66[A]` LH > `9B+K > 4A > 4B8 > 2A+BB` (90) is now my far route; `AA` LH > `6B[A] > SE [K] > SE B×3` (78) / `> SE CE` (101) near. Left: execute them under pressure |
| ~~**68**~~ | ~~Damage decomposition tests~~ | → ✅ ANSWERED (2026-11-26, §1e) |
| **65** | ⚠️ Still no solid punish game (2026-11-20). ✅ `FC 1B > BT A > 2A+BB` ~70 (crouched high) · ✅ `3B > 6B8` 48. Left: `66BB` · `A+G` as punishes — [Payoff tree](Ivy/gameplan.md#payoff-tree) |
| **66** | Throw breaks vs Hilde: dummy random throw — **react** instead of guarding. Which button breaks which throw? |
| **69** | SE: from `6B(A)` (+4) → `SE K` / `SE 4A` / `SE A+G` vs a recorded jab and a random-guard dummy. Do they duck `6B(A)`'s H 2nd hit? Does `SE (K)` stay in SE? [SE tree](Ivy/gameplan.md#advantage--se-mixup-choose-before-pressing) |
| **70** | Lows: `1B` (i28, -6) vs `B+K` / `3A+G` at the same spacing — reactable? `1K`/`2K` vs `3K` close |
| **71** | Which moves leave me BT or crouched (`FC 1B`, `B+K`, `BT B+K`)? Then `FC 3(B)` → `SL B` |
| **67** | Xianghua RE options — what does she have besides `A(A)`/`BB(B)`? |
| **80** | 🆕 Oki: KND → step back → `2A+G` as they stand. `6KB` → `1K` → `2A+G`. Does the spacing hold every time? [Gameplan](Ivy/gameplan.md#gameplan--2026-11-20) |
| **81** | 🆕 Anti-jab chart after `AK` (+6): `66B` clash vs i10 — beats highs only or mids too? `66A+B` vs i12 jab · `AK` loop vs Amy/Raphael — CH combo? [Chart](Ivy/gameplan.md#after-ak-6-on-hit--anti-jab-chart) |
| **82** | 🆕 Explore list: `3K` · `3B` · `6b8K` · `WR B+K` · `22A` · `WR BB` · `BB[B]` · `44B` · `FC 1B` · `214[B]` · hidden command grabs. Combos (read the counter): `3A+G > 66BB` 59 · `9B+K > B+K > BT A > 2A+BB` 78 (vs `214[B]` ender) · `RE [A] > SE [K] > SE 8B+K` 51 · `RE [A] > CE` 75 · `8B+K > 4B` · `FC 1B > B+K > 6KB > 214[B]` |
| **83** | 🆕 `CS` "escaped if they mash": a real break, or interrupted by an i≤14 button? |
| **84** | 🆕 `3A+G` on hit: knockdown (my note) or +16 standing (📊)? Then is `BBB` / `66BB` guaranteed? |
| — | 🆕 `BBB` follow-up: mix `4B` (pushback) and `AA` (LH vs their step) — habit check, don't autopilot `4B` |

## 🌙 Nightmare counter (Ivy) — [counter-matchup.md](Nightmare/counter-matchup.md)

> Training: record dummy Nightmare doing the move; dummy action = that move only.
> ✅ 2026-11-20 lab results: [§0](Nightmare/counter-matchup.md#0-lab-results--2026-11-20). Answered rows moved to ✅ ANSWERED below.

| # | Question |
|---|---|
| **73** | ✅ Crouch beats `6A`/`6K`/`6AA`; `FC 1B` punish connects. Left: does `FC 3A+B` work too? |
| **75** | BA vs armor: `FC 3A+B` into `6B` / `6A+B` — passes (Dustloop) or absorbed (web search)? (`8B+K` ❌ too long-ranged to matter) |
| **77** | Blocked `6(A)` → NSS: stand guard vs his NSS options; does `1K`/`2K` duck NSS `K` / `bA`? |
| **78** | ✅ Jab `A` into armor → too slow to `1K` the bubble. Left: can I **block** DV after? Then crouch NTC `KB`. Ivy kicks vs DV aGI — pass? |
| **79** | iFC cost: from standing, `FC 3(B)` vs `2K` race — is FC ~6f slower (📚 FC list from f7)? |

# ✅ ANSWERED

| # | Question | Answer |
|---|---|---|
| **31 · 32 · 68 · Q103 scaling** | How does combo scaling work? | ✅ **2026-11-26: from the game code** ([§1e](08-damage-model.md#1e-game-code-leads-2026-11-26---sc6moddingdocs)). Step multipliers ×1.0 / 0.8 / 0.7 / 0.6, then ×0.5 cap; × the starter's own factor; × counter hit (1.2), LH and Guts; fractional damage, so readouts vary ±1. **Too many inputs to predict by hand → lab combo damage directly.** No more scaling experiments |
| **72** | `1K`/`2K` vs Soul Wave windup? | ✅ **2026-11-20: ample time.** `1K` short range (CH KND → `1K`), `2K` a bit longer. [§0](Nightmare/counter-matchup.md#0-lab-results--2026-11-20) |
| **74** | Grabs vs armor? | ✅ **2026-11-20: grabs work; `2A+G`/`3A+G` (lows) pass.** Mind `2A+G` spacing (whiffs too close) |
| **76** | 22-dmg threshold? | ✅ **2026-11-20: `3B` (22) and `33_99K` pass.** `B+K` also good: steps out of Soul Wave range, CH = LH |
| **6** | Does `8B+K` **pull** the opponent in? | ✅ **2026-10-15: No — it launches vertically** (guardable BA). The pull is `6B8` catching them midair |
| TC | Does `Tech Crouch` mean the move ends crouched? | ✅ **2026-10-14: NO.** Ends crouched: `BBK`, `6BA`, `3A`. Ends standing: `3AK`, `6AA`, `66ABB`. See `Xianghua/framedata.md` lab section |
| **24** | Is `BB(B)` fast enough to reach SXS before an RE hits? | ✅ **YES, vs a full-duration RE hold.** `BB(B)`→`SXS A+B` = **LH → 88 dmg.** (Early release → the 3rd hit counter-hits the RE instead, which is why `AAA`/`BBB` once looked like they "broke" RE.) *`A(A)` too early vs a full hold — see Q57* |
| **33** | Is `BBK`'s low guaranteed after `BB` is blocked? | ✅ **2026-10-14:** vs a **standing** block, `K` still lands the low. **The whole `BBK` can be sidestepped.** Beats fixed guard, loses to step (📚 agrees) |
| **57** | `A(A)` vs RE? | ✅ **2026-10-14: depends on their RE hold.** Early release (typical, in my post-string gap) → `SXS A+B` LH immediately. Full hold → knowledge check, I'm in a 50/50: `SXS A+B` now or `2 ~ PXS` → `PXS A+B` on release. Matches 📚 Jacky15x. [RE tree](Xianghua/gameplan.md) |
| **14** | `66B[B]` — does the `[BA]` land? | ✅ Yes, but it's a **mixup with `66BB`**, not an upgrade. Hit → they **collapse to the ground**; `6BB` follows for **72** |
| **16** | `A(A)` as primary SXS entry | ⚠️ **Demoted.** Works, but `BB(B)` beats buttons it only trades with |
| **20** | Step Guard | ✅ Drilled |
| **4** | Tech crouch vs Astaroth throws | ✅ Crouching under grabs drilled (confirm the specific inputs = Q19) |
| **12** | `6B2` ender: `3B+KK` or `6KA`? | ✅ **`6KA` (76).** `3B+KK` only gets 51 — the last `K` whiffs off the LH launch height. **64 vs a wall** |
| **18** | `9KK2` vs `6B2` for PXS | ✅ `9KK2` (-5) for pressure; `6B2` (-16) **only** for the low-profile whiff punish | `3B+KK` at max range? | **Drops.** `6KA` is the guaranteed ender |
| 2 | `6AK` → `1A` LH? | Moot — `6AK` is SC-only. Retest via `3AK` (= Q10) |
| 3 | `9KK2` → PXS vs i12 high? | **See below** |
| 5 | `k6` oki vs each wakeup? | See `Xianghua/gameplan.md` oki table |
| 9 | `PXS BB` 2nd hit a guard crush? | **NO.** All-block dummy blocks both. Hit-confirm only, **-14 on block** |
| 13 | `6K(B)` safe SXS entry? | ❌ **SC-only.** *(And the old note here was wrong: `6B2` is NOT the only neutral PXS entry — `9KK2` at -5 is better)* |
| 15 | `66KAA`? | ❌ **SC-only.** Only bare `66K` is neutral |

### Q3 detail — `9KK2` → PXS
- Block **all three** → PXS crouches under their high. **Don't mash `BB`** — counter-hit mid-swing. **Wait for the whiff.**
- Block only `9K` and interrupt → **I'm -12**, jab-punishable, can't block out of it. Taking the jab > airborne counter-hit.
- vs CPU: never interrupted, but they **block `BB` on wakeup** → mix in `PXS A+G`.

---

# ⚠️ LEAKS — watch for these mid-match

- [ ] Holding `6K(A)` instead of `6KA` → -20 + accidental BHH
- [ ] Entering PXS via `3A2` (-15) / `6B2` (-16) **on block** (they're whiff-punish tools)
- [ ] Whiffing `3B`/`22B` in neutral → 40% punishes. Poke with `66K`/`6AA`
- [ ] Holding a sidestep direction → jump → death *(see Q20)*
- [ ] Holding `G` on every wakeup
- [ ] `k6` in neutral (it's a **HIGH**) or vs a blocked low
- [ ] Mashing `BB` out of PXS
- [ ] Panic-RE vs `[BA]` characters *(RE does not stop a BA — see Q21; 📚 Dustloop: Resist Impact `6+B+G`, 60 gauge, beats BA/UA ❓)*
- [ ] Continuing after a **blocked** `BBK` — I'm crouching and too negative; `WR B` loses
- [ ] Entering SXS **on block** expecting safety — **SXS has no defence**
- [ ] Charging `66B[B]` into a jab-happy opponent — use `66BB` to punish the jab
- [ ] Summing wiki damage values — **read the in-game counter**
- [ ] Failed slide inputs (`k6`→`K`, `aK`→`A`, `1kA`→`1K`) give a **different move**, not a whiff
- [ ] Soul Charge at 20% health instead of ~50%

---

# ⚠️ CLOSED-LOOP RISK

Local-only vs. one friend + CPU → **co-evolved habits**. We both build blind spots
that only work against each other.

Mitigations:
- Arcade **Very Hard** ramp (Hard is comfortable) ⬅ current
- Meterless runs as a fundamentals constraint ✅ already doing
- Deliberately using "worse" options to broaden the toolkit





