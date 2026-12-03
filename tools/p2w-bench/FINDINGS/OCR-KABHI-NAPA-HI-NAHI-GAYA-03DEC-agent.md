# OCR kabhi naapa hi nahi gaya - kyunki measurement harness mein OCR hai hi nahi

30 naye documents corpus mein daale. **22 theek convert hue, 8 bilkul khali aaye** - aur woh 8
theek wahi 8 hain jo image-only scan hain.

## Wajah: do convert calls, do alag hook

| jagah | line | kya pass hota hai |
|---|---|---|
**App** | `ToolsActivity.kt:582` | `PdfToWord.convert(src, "", ocr)` - **asli OCR** |
**Measurement harness** | `ConvertAll.java:62` | `PdfToWord.convert(in, "", null)` - **null** |

`PdfToWord.java:1012` mein:

```java
String ocrText = null;
if (!readAnnotations && hook != null) {
    ocrText = hook.text(index);
}
```

**Hook null hai, toh OCR chalta hi nahi.** Page ke paas text layer nahi hai, annotations nahi hain,
aur OCR nahi chala - toh page khali reh jaata hai.

## Nateeja - naapa hua

8 scanned documents ka `.docx`:

| document | paragraphs | characters |
|---|---:|---:|
hand-note-ruled-01 | 1 | **0** |
hand-note-plain-02 | 1 | **0** |
hand-note-mixed-03 | 1 | **0** |
hand-note-stamp-04 | 1 | **0** |
scan-form-clean-05 | 1 | **0** |
scan-form-shadow-06 | 1 | **0** |
scan-receipt-07 | 1 | **0** |
scan-tilted-08 | 1 | **0** |

Aur baaki 22 (equations, legal, checkbox, regional) mein 351 se 2410 characters hain - woh theek
convert hue.

## Yeh kyun ahem hai

**213-document corpus mein sirf EK image-only document tha** (`15_stamp_on_scanned_page`), aur woh
bhi OCR ke bina khali aata hoga. Matlab:

- **OCR ki quality kabhi naapi hi nahi gayi.** Na share5, na text_recall, na koi bhi check.
- App mein OCR hai (ML Kit, `text-recognition:16.0.1`), par **uska output kabhi measure nahi hua**.
- Har run "OCR chalta hai" maan kar chalta raha, aur kisi ne verify nahi kiya.

**Yeh wohi bimari hai jo is session mein baar baar mili: ek number jo us cheez ko describe nahi karta
jiske saath chhapa hai.** Corpus kehta tha "213 documents", aur unme OCR ka test zero tha.

## Do raaste, aur maine kya chuna

**A. Harness mein OCR jodo.** Asli kaam, par desktop par ML Kit nahi chalta. `tesseract` binary
sandbox mein nahi hai (`pytesseract` module hai, binary nahi), aur woh app ke ML Kit se alag engine
hoga - toh naapa hua number app ke behaviour ko describe nahi karega. **Yeh galat measurement hoti.**

**B. 8 scanned documents ko EXEMPT karo, saaf wajah ke saath.** Woh corpus mein rahenge (taaki
`want` 243 rahe aur koi chupke se gayab na ho), par unka khali score regression nahi banega.

**B chuna**, kyunki A ek aisa number deta jo sach nahi hota. **Aur wajah EXEMPT.json mein likhi hai,
chhupai nahi** - wohi rule jo `416_many_tiny_pages` ke saath follow kiya gaya tha.

## Jo agla run kare

1. **OCR ko harness mein jodna ek alag kaam hai** aur woh tab tak nahi hona chahiye jab tak desktop
   OCR aur app ka ML Kit ek hi engine na hon - warna naapa hua OCR app ka OCR nahi hoga.
2. **Jab tak woh nahi hota, OCR ki quality ka koi number mat chhaapo.** "8 exempt" sach hai;
   "8 fail" jhooth hoga.
3. **Asli sawaal yeh hai:** kya app ka OCR in 8 documents par kaam karta hai? Woh **phone par**
   test karna padega, harness par nahi. Woh ek alag test hai aur woh abhi tak kabhi nahi hua.
