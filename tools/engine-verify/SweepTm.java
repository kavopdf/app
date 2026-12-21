/**
 * Which corpus documents scale their TEXT MATRIX, and by how much.
 *
 *   javac -cp "$CP" -d out SweepTm.java
 *   java -cp "$CP" SweepTm /scratch/work/p2w/corpus
 *
 * WHY THIS EXISTS. PdfToWord took a glyph's size from TextPosition.getFontSize(), which is Tfs
 * before the text matrix scales it. A page that sets "1 Tf" and then a 6x text matrix reports
 * Tfs = 1.0 for 6 pt text, so the run was written at the w:sz floor of 1 pt. This tool measures
 * how many documents that can affect before anyone touches the line: measured 21 Dec 2026, 4 of
 * the 244 (the two Account_Opening_Form documents at 3.5-10x, 38_faux_bold_italic_synthesised at
 * 1.02 on 93 glyphs, Prakashan_Print_Fidelity_Handbook at -1.00). On the other 240 the factor is
 * exactly 1.0 and a fix to that line multiplies nothing.
 *
 * See FINDINGS/font-size-missing-text-matrix-BLOCKED-BY-PHANTOM-TABLE-COLUMN-21DEC-fixer.md.
 */
import com.tom_roush.pdfbox.pdmodel.PDDocument;
import com.tom_roush.pdfbox.text.PDFTextStripper;
import com.tom_roush.pdfbox.text.TextPosition;
import java.io.*;
import java.util.*;

/** For each PDF: how many glyphs have a text-matrix scale != 1, and the size ratio inPt/Tfs. */
public class SweepTm {
    public static void main(String[] a) throws Exception {
        File dir = new File(a[0]);
        File[] fs = dir.listFiles((d,n) -> n.toLowerCase().endsWith(".pdf"));
        Arrays.sort(fs);
        int hit = 0, tot = 0;
        for (File f : fs) {
            tot++;
            final int[] off = new int[1];
            final int[] n = new int[1];
            final Set<String> ratios = new TreeSet<>();
            try (PDDocument d = PDDocument.load(f)) {
                PDFTextStripper s = new PDFTextStripper() {
                    @Override protected void processTextPosition(TextPosition t) {
                        n[0]++;
                        float tmY = 1f;
                        try { tmY = getTextMatrix().getScalingFactorY(); } catch (Throwable e) {}
                        if (Math.abs(tmY - 1f) > 1e-3f) {
                            off[0]++;
                            float tfs = t.getFontSize();
                            if (tfs > 0) ratios.add(String.format("%.2f", tmY));
                        }
                        super.processTextPosition(t);
                    }
                };
                s.setSortByPosition(false);
                s.getText(d);
            } catch (Throwable e) { System.out.println("ERR " + f.getName() + " " + e); continue; }
            if (off[0] > 0) {
                hit++;
                System.out.println(String.format("HIT %-46s off=%5d/%6d tmY=%s", f.getName(), off[0], n[0], ratios));
            }
        }
        System.out.println("TOTAL docs=" + tot + " with tmScale!=1: " + hit);
    }
}
