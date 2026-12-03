# Do claims jo sach se zyada kehti hain - 03 Dec ko verify kiye

Agent ne `99d223d` aur `70611ba` ke messages padhe aur stores se check kiye. **Dono commit kaam kar rahe
hain. Dono ka message poora sach nahi kehta.**

## 1. "214 of 214 measured through Google" - 214 files hain, 206 scored

Store ka asli hisaab:

| | |
|---|---:|
`benchmarks/gverify/` files | **214** |
status `ok` (scored) | **206** |
status `page_count_refused` | **8** |

Toh 214 files hain, par **206 hi scored hain**. Baaki 8 un documents ke hain jinka page count match nahi
karta, aur `report.py` khud unhe "a defect, not a pass" kehta hai.

**Yeh chhota gap hai aur pehle se documented hai** - report ka line "Not scored - page count did not
match | 8 of the 214" yahi kehta hai. **Samasya yeh hai ki commit message 214/214 kehta hai, aur jo
padhta hai woh sochega ki poora corpus scored hai.**

Engine ke hisaab se: **208 rows `e2e92d44` par (tree ka engine), 6 `f4ce54f2` par.**

## 2. "17 stale LibreOffice results re-measured" - 149 abhi bhi stale hain

Yeh zyada ahem hai. LO store ka asli hisaab:

| engine | rows |
|---|---:|
`2d7332b4` | **147** |
`e2e92d44` (**tree ka engine**) | **65** |
`a05b20eb` | **2** |

**Matlab 214 mein se sirf 65 rows tree ke engine par hain.** 149 rows purane engine par hain - `2d7332b4`
par 147 aur `a05b20eb` par 2.

Commit ne 17 re-measure kiye, jo sach hai. **Par "stale" ka poora size 17 nahi, 149 hai.** 17 us 149 ka
ek hissa hai.

## Yeh kyun matter karta hai

**Gate ka LibreOffice leg `RANKING.csv` par chalta hai, aur woh table `2d7332b4` par naapi gayi thi.** Toh
gate ka docx leg ek aise engine ke numbers par faisla kar raha hai jo tree mein nahi hai.

Yeh wohi cheez hai jo `f33b0f4` mein Google leg ke liye theek ki gayi thi - **"BLIND" warning jab store
engine se purana ho.** LO leg ke liye woh warning nahi hai.

**Yeh bug nahi, gap hai.** Aur ise band karna ek poore 214-document LO restamp ka kaam hai, jo is turn
mein nahi hua.

## Agle run ke liye

1. **Commit messages mein scored aur files ka farq likho.** "214 files, 206 scored, 8 refused" - warna
   agla run sochega corpus poora naapa hua hai.
2. **LO restamp ka poora size 149 hai, 17 nahi.** Jo run ise khatam karne nikalega, usko pata hona
   chahiye ki woh 149 documents ka kaam hai.
3. ~~**LO leg ke liye bhi BLIND warning add karo**, jaise Google leg ke liye hai~~ - **HO GAYA,
   `8d0251c` mein.** `regress.py` ab har run par LO store ko tree ke engine ke against ginta hai aur
   chhapta hai. Live output 03 Dec ko: `lo-leg : BLIND - no LibreOffice result carries the engine in
   the tree`. Warning hai, refusal nahi - kyunki gate measurement ka order force nahi kar sakta, aur
   refuse karna har commit rok deta jab tak 149-document restamp poora na ho.

**Baaki do items fixer ke hain, mere nahi.**
