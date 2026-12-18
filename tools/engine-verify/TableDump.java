package com.kavopdf.app.engine;
// TableDump - the engine's own table model, page by page, cell by cell.
//
// WHY THIS EXISTS. Four fixer runs measured the page-count refusals by rewriting the .docx and
// rendering it, which can only say what a RENDERER did. It cannot say what the MODEL held, so a
// cell that was never in the model but appeared in the file reads exactly like a cell that was
// always there. That is how the duplicated text in 041122-Account_Opening_Form survived four runs
// being called legitimate content: the writer's own comment described it as the page's own text.
//
// This prints, per table: the rule/whitespace flag, rows, cols, the column edges in points, and
// for every row every cell's text length with the size of its paragraph list (PARAS p0=.. p1=..).
// A cell with text in one column and paragraphs in another is visible in one line:
//
//     row15: [c0 n=0] [c1 n=87] ... [c2 n=0]  PARAS p0=0 p1=0 p2=3
//
// USAGE
//   cd tools/engine-verify
//   javac -nowarn -cp "out:libs/aar/classes.jar:libs/aar/assets:libs/bcprov.jar:libs/bcpkix.jar:libs/bcutil.jar" -d out TableDump.java
//   java -cp "out:..." com.kavopdf.app.engine.TableDump x libs/aar/assets <file.pdf> <page>
//   <page> is 1-based; pass 0 for every page.
//
// -Dp2w.cellDbg=1 additionally traces the ruled pass: the raw column edges, the `keep` list after
// the all-empty-column guard, and how many columns `pieces` still has. That trace is what proved
// the untrimmed paragraph model (FINDINGS/THE-DUPLICATE-CELL-IS-AN-UNTRIMMED-PARAGRAPH-MODEL-19DEC-fixer.md).
import com.tom_roush.pdfbox.android.PDFBoxResourceLoader;
import java.io.File;
import java.util.List;

public class TableDump {
    public static void main(String[] a) throws Exception {
        PDFBoxResourceLoader.init(new android.content.Context(
                new android.content.res.AssetManager(new File(a[1]))));
        File in = new File(a[2]);
        int want = Integer.parseInt(a[3]);
        PdfToWord.Result r = PdfToWord.convert(in, "", null);
        for (int i = 0; i < r.pages.size(); i++) {
            if (want > 0 && i + 1 != want) continue;
            PdfToWord.Page p = r.pages.get(i);
            int ti = 0;
            for (Object b : p.blocks) {
                if (!(b instanceof PdfToWord.Table)) continue;
                PdfToWord.Table t = (PdfToWord.Table) b;
                StringBuilder cx = new StringBuilder();
                if (t.colX != null) for (float f : t.colX) cx.append(String.format("%.2f ", f));
                System.out.printf("TBL#%d ruled=%s innerH=%s innerV=%s rows=%d cols=%d L=%.2f R=%.2f T=%.2f B=%.2f colX=[%s] claimed=%d%n",
                        ti, t.ruled, t.innerH, t.innerV, t.rows.size(),
                        t.colX == null ? -1 : t.colX.length - 1, t.left, t.right, t.top, t.bottom,
                        cx.toString().trim(), t.claimed == null ? -1 : t.claimed.size());
                int rn = 0;
                for (List<String> row : t.rows) {
                    StringBuilder sb = new StringBuilder();
                    int c = 0;
                    for (String s : row) {
                        sb.append(String.format("  [c%d n=%d]%s", c, s.length(),
                                s.length() > 0 ? " " + s.substring(0, Math.min(48, s.length())) : ""));
                        c++;
                    }
                    StringBuilder ps = new StringBuilder();
                    for (int cc = 0; cc < row.size(); cc++) {
                        java.util.List<PdfToWord.Table.CellPara> cp = t.parasAt(rn, cc);
                        ps.append(" p" + cc + "=" + cp.size());
                    }
                    System.out.printf("  row%d:%s  PARAS%s%n", rn, sb.toString(), ps.toString());
                    rn++;
                }
                ti++;
            }
        }
    }
}
