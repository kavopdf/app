# Do refutations jo reports mein thin par repo mein nahi

03 Dec ko saari 117 dated reports scan ki gayi. 56 refuted statements mile. **Do aise mile jo
`FINDINGS/` aur `HANDOFF.json` mein kahin nahi hain** - matlab agla run unhe dobara try kar sakta hai,
aur woh do mehnat ke ghante hain.

## 1. `18_displacement` ko partial-spend se theek karna REFUTED hai

Report ke shabd:

> "18_displacement is REFUTED as a partial-spend problem, and the refutation is a Google measurement
> with a control. `68_journal_wide_table_spanning` - the largest gap in the corpus, 144 pt - scored
> 41/42 on the unmodified engine and 40/42 with the partial spend: 18_displacement unchanged at
> source=0 render=1, plus a new 59_shape_anchor. The change preserved before + line to the twip on all
> 51 documents it touched."

**Iska matlab saaf hai: gap ko aadha-aadha spend karke 18_displacement theek nahi hota.** Sabse bade gap
wale document par bhi kuch nahi badla, aur ek naya check toot gaya.

**Yeh usi class ka kaam hai jo 84-document regression hai.** Toh agla run jo soche "gap ka kuch karo",
usko pehle yeh padhna chahiye.

## 2. Flush-by-top patch PROVEN hai, par 18_displacement todta hai - aur teen guess REFUTED hain

Report ke shabd:

> "Re-apply `FINDINGS/rules-flush-by-top-WORKS-DISPLACES-055000-f1x.patch` with `git apply` - the
> flush-by-top change is PROVEN (18centred: 0->2 pBdr, 2->0 drawings, both rules at the page's own ys
> 110.0 and 793.89, **32strokelines FAIL->PASS in Google**) and it is the precondition the last three
> runs were missing. Then fix the ONE thing it breaks: 18displacement. It is **NOT the gap** (border 1
> lands within 0.5 pt of its rule), **NOT the below=flowBoxPt*(1-LINEBASE) term** (flowBoxPt is 0 when
> the rule is flushed) and **NOT the kind!=0 guard** (removing it changed nothing). It is the reader's
> position AFTER the carrier paragraph."

**Teen alag-alag guess pehle hi refute ho chuke hain. Chautha - reader ki position carrier paragraph ke
baad - abhi tak test nahi hua.**

Yeh ahem hai kyunki patch khud **proven** hai: 32strokelines Google mein FAIL se PASS hota hai. Sirf ek
cheez todta hai, aur uske teen se zyada raaste band ho chuke hain.

## Kya karna chahiye

**Agla run in dono ko dobara na khode.** Jo bhi 18_displacement par kaam kare, uske paas ab yeh list hai:

| Approach | Status |
|---|---|
partial spend (gap ko aadha baantna) | **REFUTED** - Google measurement, control ke saath |
gap | **REFUTED** - border 1 apni rule se 0.5 pt ke andar |
`below = flowBoxPt * (1 - LINEBASE)` | **REFUTED** - flush hone par flowBoxPt 0 hai |
`kind != 0` guard | **REFUTED** - hataane se kuch nahi badla |
reader ki position carrier paragraph ke baad | **UNTESTED** - yahi bacha hai |

## Yeh file kyun bani

Kyunki yeh refutations **reports mein thin aur repo mein nahi**. Ek report padhne wala hi unhe jaanta
tha, aur report padhna har run ka kaam nahi. Repo hi woh jagah hai jahan "yeh pehle try ho chuka hai"
zinda rehta hai.
