import com.kavopdf.app.engine.DocxWriter;
import com.kavopdf.app.engine.PdfToWord;
import com.kavopdf.app.engine.TxtWriter;
import com.kavopdf.app.engine.ReadingOrder;
import com.tom_roush.pdfbox.android.PDFBoxResourceLoader;

import java.io.File;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;

/**
 * Converts every PDF in a folder to .docx and .txt in one JVM.
 *
 *   java ConvertAll <inDir> <outDir>
 *
 * Same Result for both outputs, exactly as ConvertOne, so the .txt cannot describe a
 * different document from the .docx. One JVM for the whole corpus because starting a
 * JVM per document is 90 % of the wall time when the conversion itself is 0.3 s.
 */
public class ConvertAll {
    /**
     * The OCR the phone has and this harness did not.
     *
     * The app OCRs a page with no text layer - ToolsActivity.kt:483 `WordOcr` renders it with
     * Android's PdfRenderer and reads it with ML Kit. This harness passed `null` as the OcrHook
     * because ML Kit is Android-only, so every scanned PDF converted to a .docx carrying the page
     * image and a .txt of 0 bytes. Measured 03 Dec on the eight image-only scans: all eight came
     * out `applicable = 0` in RANKING-TXT.csv - twelve .txt checks abstained because there was no
     * text on either side to compare. That is not the documents being clean and it is not them
     * failing; it is the harness refusing to look.
     *
     * `ocr-sidecar.py` reads those pages with RapidOCR and writes `<name>.ocr.json` beside the PDF.
     * This reads it. The engine is untouched: the same OcrHook interface the phone fills, filled
     * from a file instead. A page the sidecar has no text for returns null, so a genuinely
     * unreadable page is still reported rather than silently invented.
     */
    private static PdfToWord.OcrHook sidecarHook(File pdf) {
        File side = new File(pdf.getParentFile(), pdf.getName().replaceFirst("\\.pdf$", "") + ".ocr.json");
        if (!side.isFile()) return null;
        final List<String> pages = new ArrayList<>();
        try {
            String json = new String(Files.readAllBytes(side.toPath()), StandardCharsets.UTF_8);
            int i = json.indexOf("[");
            int end = json.lastIndexOf("]");
            if (i < 0 || end <= i) return null;
            String body = json.substring(i + 1, end);
            StringBuilder cur = new StringBuilder();
            boolean inStr = false, esc = false, isNull = false;
            for (int k = 0; k < body.length(); k++) {
                char c = body.charAt(k);
                if (inStr) {
                    if (esc) {
                        // A JSON ESCAPE IS NOT THE LETTER AFTER THE BACKSLASH. This appended `c`
                        // verbatim, so "Dear Sir,\nI am writing" arrived as "Dear Sir,nI am writing" -
                        // measured 03 Dec on hand-note-ruled-01, whose .txt read
                        // "Dear Sir,nI am writing to confirm...". Every newline the OCR produced
                        // became a literal `n`, which turns a paragraph into one line of noise and
                        // is exactly the kind of defect the .txt checks exist to catch.
                        switch (c) {
                            case 'n': cur.append('\n'); break;
                            case 't': cur.append('\t'); break;
                            case 'r': cur.append('\r'); break;
                            case 'b': cur.append('\b'); break;
                            case 'f': cur.append('\f'); break;
                            case '"': cur.append('"'); break;
                            case '\\': cur.append('\\'); break;
                            case '/': cur.append('/'); break;
                            default: cur.append(c); break;
                        }
                        esc = false;
                    }
                    else if (c == '\\') esc = true;
                    else if (c == '"') { inStr = false; }
                    else cur.append(c);
                } else if (c == '"') {
                    inStr = true; cur.setLength(0);
                } else if (c == 'n' && body.startsWith("null", k)) {
                    isNull = true;
                } else if (c == ',') {
                    if (!isNull) pages.add(cur.toString());
                    else pages.add(null);
                    cur.setLength(0); isNull = false;
                }
            }
            if (inStr || cur.length() > 0 || isNull) pages.add(isNull ? null : cur.toString());
        } catch (Exception e) {
            return null;
        }
        if (pages.isEmpty()) return null;
        return new PdfToWord.OcrHook() {
            @Override public String text(int pageIndex) {
                if (pageIndex < 0 || pageIndex >= pages.size()) return null;
                String t = pages.get(pageIndex);
                return (t == null || t.trim().isEmpty()) ? null : t;
            }
        };
    }

    /** The asset folder, looked for where it actually is rather than assumed. */
    private static File findAssets() {
        String[] candidates = {
                "libs/aar/assets",
                "tools/engine-verify/libs/aar/assets",
                "../libs/aar/assets",
        };
        for (String c : candidates) {
            File f = new File(c);
            if (f.isDirectory()) return f;
        }
        return null;
    }

    public static void main(String[] a) throws Exception {
        if (a.length < 2) {
            System.err.println("usage: ConvertAll <inDir> <outDir>");
            System.exit(2);
        }
        // The font resources are what make text extraction work at all. With the wrong
        // path PDFBox returns no glyphs and every document converts to an empty file that
        // still reports success - a rebuild on 7 Nov produced 208 blank documents and said
        // "done: 208 files, 0 failed". So the path is found rather than assumed.
        String configured = System.getProperty("p2w.assets");
        File assets = configured != null ? new File(configured) : findAssets();
        if (assets == null || !assets.isDirectory()) {
            System.err.println("no PDFBox asset folder. Run this from tools/engine-verify, "
                    + "or pass -Dp2w.assets=/path/to/libs/aar/assets");
            System.exit(2);
        }
        PDFBoxResourceLoader.init(new android.content.Context(
                new android.content.res.AssetManager(assets)));

        File inDir = new File(a[0]);
        File outDir = new File(a[1]);
        outDir.mkdirs();
        File[] files = inDir.listFiles((d, n) -> n.toLowerCase().endsWith(".pdf"));
        if (files == null) { System.err.println("no pdfs in " + inDir); System.exit(2); }
        Arrays.sort(files);
        int bad = 0;
        for (File in : files) {
            String base = in.getName().replaceFirst("\\.pdf$", "");
            try {
                PdfToWord.Result r = PdfToWord.convert(in, "", sidecarHook(in));
                PdfToWord.classifyHeadings(r);
                // The reading order is part of the document, so it is decided here - before
                // either writer, once - and both writers then read the same page. It used to be
                // decided inside DocxWriter.write, on the page itself, which made the .txt a
                // function of whether the .docx had been written first. -Dp2w.readingOrder=false
                // is the before-side of the measurement: the page as the PDF drew it.
                if (!"false".equals(System.getProperty("p2w.readingOrder"))) {
                    ReadingOrder.apply(r);
                }
                // -Dp2w.noDocx=true writes the .txt WITHOUT the .docx write. It exists for
                // tools/p2w-bench/check-writer-independence.py, which runs the corpus both ways
                // and fails if a single .txt differs: the .txt must be a function of the PDF and
                // not of whether the .docx writer ran first (SECTOR 19).
                boolean wantDocx = !"true".equals(System.getProperty("p2w.noDocx"));
                DocxWriter.Stats ws = wantDocx
                        ? DocxWriter.write(r, new File(outDir, base + ".docx"))
                        : new DocxWriter.Stats();
                TxtWriter.write(r, new File(outDir, base + ".txt"), in);
                // An empty Result is not a conversion. It means the fonts did not load,
                // or the page really holds nothing - and either way a .docx with no
                // paragraphs must not be counted as a success.
                // AN EMPTY RESULT IS NOT A CONVERSION - BUT A SCANNED PAGE IS NOT AN EMPTY RESULT.
                //
                // This read `if (r.paragraphCount() == 0)` and called that a failure. Measured
                // 03 Dec on the eight image-only documents added that day: every one produced a
                // .docx carrying the whole page as an image - hand-note-ruled-01 came out 8.7 MB
                // with word/media/image1.png at 2481x3507, and soffice renders it to a 1.3 MB PDF
                // without complaint. The conversion worked. The check was counting paragraphs and
                // a page that is one photograph has none.
                //
                // So the question is whether the .docx carries anything at all: paragraphs OR
                // images. A page with neither is the failure this guard is for - the fonts did not
                // load, or the page really holds nothing.
                if (r.paragraphCount() == 0 && r.report.images == 0) {
                    System.err.println("EMPTY  " + in.getName()
                            + " - no paragraphs and no images, so this conversion did not work");
                    bad++;
                    continue;
                }
                System.out.println(base + "\tpages=" + r.report.pages
                        + "\tparagraphs=" + r.paragraphCount()
                        + "\tzeroGap=" + ws.zeroGap
                        + "\tzeroGapWorst=" + Math.round(ws.zeroGapWorstPt * 10f) / 10f
                        + "\tzeroGapInCol=" + ws.zeroGapInCol
                        + "\tzeroGapAnchored=" + ws.zeroGapAnchored
                        + "\tzeroGapNoRoom=" + ws.zeroGapNoRoom
                        + "\timages=" + r.report.images
                        + "\timagesFailed=" + r.report.imagesFailed
                        + "\timagesRecovered=" + r.report.imagesRecovered);
                for (String note : r.report.notes) {
                    System.out.println("  NOTE " + base + "  " + note);
                }
            } catch (Throwable t) {
                bad++;
                System.out.println(base + "\tFAILED\t" + t);
            }
        }
        System.out.println("done: " + files.length + " files, " + bad + " failed");
    }
}
