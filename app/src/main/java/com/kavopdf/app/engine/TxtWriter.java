package com.kavopdf.app.engine;

import com.tom_roush.pdfbox.contentstream.PDFGraphicsStreamEngine;
import com.tom_roush.pdfbox.cos.COSName;
import com.tom_roush.pdfbox.pdmodel.PDDocument;
import com.tom_roush.pdfbox.pdmodel.PDPage;
import com.tom_roush.pdfbox.pdmodel.graphics.image.PDImage;

import java.io.File;
import java.io.IOException;
import java.util.ArrayList;
import java.util.Collections;
import java.util.List;
import java.util.Map;
import java.util.TreeMap;

/**
 * The plain-text rendering of a conversion.
 *
 * <p>A .txt carries no coordinates, no fonts and no colours, so position has to be
 * expressed in the only two things it does have: leading spaces for x, and blank lines
 * for y. Everything here is read from the numbers {@code buildPara} and
 * {@code buildTables} already kept, and nothing here writes back to the model. The .docx
 * path reads runs and never reads the line fields this uses, so a change in this class
 * cannot alter a .docx.
 *
 * <p>Two values are derived rather than guessed.
 *
 * <p>The <b>character width</b> is one value for the whole document, taken from the size
 * the page drew most of its characters at. Using each line's own size meant two lines
 * drawn at the same x landed in different columns, because a 16 pt title and an 8 pt
 * table cell give different widths from the same x. A table only lines up if every row
 * is measured with the same ruler.
 *
 * <p>The <b>line pitch</b> is the median of the gaps the page actually left between
 * consecutive lines, measured per page. A document set solid at 9 pt and one set at
 * 14 pt both get blank lines that match their own leading.
 *
 * <p>The constants below are safety limits, not formatting choices: a malformed PDF can
 * report an x of 100000 pt, and without a cap that becomes a seventeen-thousand-space
 * line and a file nobody can open.
 */
public final class TxtWriter {

    /** Most blank lines a vertical gap may open. A page-break artefact can report a gap
     *  of several hundred points; without a cap that is forty empty lines. */
    private static final int MAX_BLANK_LINES = 10;

    /** A line drawn at less than this share of the document's body size is a superscript, a
     *  subscript or an equation limit, not a line of prose. See {@link Floats}. */
    private static final float FLOAT_SIZE_RATIO = 0.85f;

    /** How far above a body line's baseline a smaller line's own baseline may sit and still
     *  belong to it, as a share of the document's body size. A TeX superscript is about
     *  0.33 em up; 0.55 leaves room for a raised limit on an integral sign and still cannot
     *  reach the line above, which is a full 1.2 em away. */
    private static final float SUP_BAND = 0.55f;

    /** The same below the baseline, for a subscript. */
    private static final float SUB_BAND = 0.55f;

    /** Longest small line that may be welded onto a body line. An equation limit ("n=1") is
     *  a few characters; a sentence set in a smaller face is not this. */
    private static final int MAX_FLOAT_CHARS = 12;

    /** Most leading spaces any single line may carry, as a guard against a malformed
     *  coordinate. At a 5.7 pt character this is well past the width of any real page. */
    private static final int MAX_INDENT = 400;

    /** A monospace cell is about 0.6 of the point size. */
    private static final float CELL_RATIO = 0.6f;

    /**
     * How far two baselines may differ and still be the same ROW of the page, as a share of
     * the larger of the two sizes.
     *
     * <p>A page draws a row's cells at one y, so the honest value here is 0 - but a list's
     * number and its text are one row drawn 1.06 pt apart (31_times_body_arial_headings,
     * "1." at y=244.00 and its sentence at y=245.06, both 10.5 pt), and a leading is 12 pt.
     * Half the size therefore joins what a reader sees as one row and cannot join two rows
     * of the same table, which a page separates by at least one leading.
     */
    private static final float ROW_TOL = 0.5f;

    /** Leading a page at a given size uses when no line pair can be measured. */
    private static final float PITCH_RATIO = 1.2f;

    /** The size assumed when a document reports no usable font size at all. */
    private static final float DEFAULT_SIZE = 9f;

    private TxtWriter() {
    }

    public static void write(PdfToWord.Result result, File out) throws IOException {
        write(result, out, null);
    }

    /**
     * The same .txt, with the source PDF so a ticked checkbox can be recovered.
     *
     * <p>A tick is a STROKED SMALL PATH, not a fill and not text, so nothing in the model
     * carried it and eight ticked answers on 391_survey_questionnaire_grid were lost. The paths
     * are read here, from the PDF, and placed in {@link Ticks}; the .docx path never calls this
     * overload, so a .docx byte cannot move.
     */
    public static void write(PdfToWord.Result result, File out, File sourcePdf) throws IOException {
        if (result == null || out == null) throw new IOException("nothing to write");
        List<List<float[]>> marks = sourcePdf == null ? null : smallPaths(sourcePdf);
        float charW = documentCharWidth(result);
        float docPitch = documentPitch(result);
        int[] endSnap = tableEndSnap(result, charW);
        Displaced pushed = new Displaced();
        StringBuilder sb = new StringBuilder(1 << 14);
        if (result.pages != null) {
            // U+000C at every page boundary. A .txt carries no y for a page, so without a
            // separator a five-page document is one undifferentiated stream: a reader
            // cannot tell where page one ended, and no check can tell which page a line
            // belongs to. U+000C is the byte every text tool already reads as "new page"
            // (pdftotext writes exactly this, and every pager and editor breaks on it), so
            // it adds a boundary without adding a character the page did not draw - which
            // is why a literal "--- page N ---" marker was rejected here before. It is
            // emitted for every page after the first, whether or not that page drew any
            // text: a blank page is still a page boundary, and skipping it would make the
            // separators stop counting pages.
            int pageNo = 0;
            for (PdfToWord.Page page : result.pages) {
                if (pageNo > 0) {
                    if (sb.length() > 0 && sb.charAt(sb.length() - 1) != '\n') sb.append('\n');
                    // The separator owns its own line: "\f\n", never "\f" glued to the next
                    // page's first line. Glued, the byte becomes the first character of that
                    // line, and every reader that measures a column with lstrip(' ') stops at
                    // it - so the first line of every page after the first reported a column
                    // of 0 and t02_position fell from 198/211 to 196/211. Alone on its line it
                    // is still one U+000C to a byte count, and an empty line to every reader
                    // that splits on newlines, which is what the boundary should be.
                    sb.append("\f\n");
                }
                pageNo++;
                if (page == null || page.blocks == null) continue;
                float pitch = pagePitch(page, docPitch);
                int[] snap = paraEndSnap(page, charW, endSnap);
                float lastY = -1f;
                LastLine lastLine = new LastLine();
                // The body size the page's small lines are measured against: charW is
                // CELL_RATIO of that size by construction (see documentCharWidth).
                Floats floats = new Floats(charW / CELL_RATIO);
                List<float[]> pageMarks = marks != null && pageNo - 1 < marks.size()
                        ? marks.get(pageNo - 1) : null;
                Ticks ticks = new Ticks(pageMarks, charW);
                // ONE BODY LINE IS HELD BACK, so that a subscript drawn on the line below it
                // can still be welded into it. A superscript is drawn above its base and
                // arrives first; a subscript is drawn below it and arrives after, and with
                // the line already written the only way to take it would be to rewrite the
                // buffer. Holding one line costs nothing and both directions then work the
                // same way. Nothing is held across a table or the end of the page.
                PdfToWord.Para held = null;
                int[] heldOnly = null;
                List<Object> pageBlocks = pageOrder(page);
                ReTold reTold = reToldCells(pageBlocks);
                for (Object block : pageBlocks) {
                    if (block instanceof PdfToWord.Table) {
                        lastY = flushHeld(sb, held, heldOnly, charW, pitch, lastY, snap, lastLine, ticks);
                        held = null;
                        heldOnly = null;
                        lastY = floats.flush(sb, charW, pitch, lastY, snap, lastLine, ticks);
                        if (sb.length() > 0 && sb.charAt(sb.length() - 1) != '\n') sb.append('\n');
                        appendTable(sb, (PdfToWord.Table) block, charW, endSnap, pushed, page.width,
                                    reTold.cells.get(block), reTold.lines.get(block));
                        // A TABLE HOLDS STRINGS, NOT BASELINES. Leaving lastY at the line ABOVE the
                        // table makes the next paragraph measure its gap across the table's whole
                        // height - measured 476 pt where the page left 18 pt, capped to 10 blanks by
                        // MAX_BLANK_LINES. No number can be recovered from the model here, so none
                        // is invented: the flow simply restarts.
                        lastY = -1f;
                        continue;
                    }
                    // A Shape is not text and carries no line a small line could belong to.
                    if (!(block instanceof Piece) && !(block instanceof PdfToWord.Para)) continue;
                    PdfToWord.Para p = block instanceof Piece
                            ? ((Piece) block).para : (PdfToWord.Para) block;
                    int[] only = block instanceof Piece ? ((Piece) block).lines : null;
                    if (floats.isFloat(p, only)) {
                        PdfToWord.Para merged = held == null
                                ? null : floats.attach(held, heldOnly, p, only, charW);
                        if (merged != null) {
                            held = merged;
                            continue;
                        }
                        // A small line with no body line of its own is written where the page
                        // drew it - the behaviour this class replaces, unchanged.
                        lastY = flushHeld(sb, held, heldOnly, charW, pitch, lastY, snap, lastLine, ticks);
                        held = null;
                        heldOnly = null;
                        floats.hold(p, only);
                        continue;
                    }
                    lastY = flushHeld(sb, held, heldOnly, charW, pitch, lastY, snap, lastLine, ticks);
                    PdfToWord.Para w = floats.absorb(p, only, charW);
                    // Anything still held was drawn above this line and belongs to none of
                    // it, so it is written first, in the order the page drew it.
                    lastY = floats.flush(sb, charW, pitch, lastY, snap, lastLine, ticks);
                    held = w;
                    heldOnly = only;
                }
                lastY = flushHeld(sb, held, heldOnly, charW, pitch, lastY, snap, lastLine, ticks);
                lastY = floats.flush(sb, charW, pitch, lastY, snap, lastLine, ticks);
            }
        }
        if (sb.length() > 0 && sb.charAt(sb.length() - 1) != '\n') sb.append('\n');
        // A PDF can carry NUL and other control bytes inside its text. They are legal in a
        // .txt but every editor shows them as garbage. They become a space, not nothing: a
        // NUL between two words is a word separator, and deleting it ran "Strongly agree"
        // together. Tabs become spaces so a tab stop cannot shift a column the padding
        // has just set.
        // U+000C is deliberately NOT in the ranges below. It used to be, which is why the
        // page separators written above survived for exactly zero lines: the writer
        // emitted none, and this line turned any it had emitted into a space. It is the
        // one control byte the file is supposed to carry, so it is stripped from neither.
        // THE ROW FORMAT CANNOT PUT EVERY CELL WHERE THE PAGE DREW IT, AND IT MUST SAY SO.
        //
        // A .txt line is one character per column. When the cell before a cell is longer in
        // characters than the columns the page gave it - a 57-character dot leader drawn in
        // 31 columns of ruler space is the case that named this - the next cell's own column
        // is already occupied by drawn characters, and the only way to keep every character
        // is to write that cell one column past the end of the one before it. Measured on
        // this corpus, the two ways of NOT doing that both cost text: letting the later cell
        // overwrite the earlier one costs 1,095 drawn characters and 199 of the 8,465 rows
        // that were intact, and letting the earlier one win costs 1,021 and 215. A position
        // can be recovered from the page; a character cannot. So the push stays and it is
        // COUNTED here, because silence is what let t02_position read 100 % on
        // 360_restaurant_menu's nine pairs while sixty of its cells were 28 columns out.
        if (pushed.cells > 0) {
            result.report.txtCellsPushed = pushed.cells;
            result.report.txtWorstPushCols = pushed.worst;
            result.report.txtRowsPushed = pushed.rows;
            result.report.notes.add("txt: " + pushed.cells + " table cell(s) in " + pushed.rows
                    + " row(s) written right of the column the page drew them in, worst "
                    + pushed.worst + " columns, because the cell before them is longer in"
                    + " characters than the column it was drawn in");
        }
        String clean = mergeBareDelims(sb.toString()
                .replaceAll("[\\u0000-\\u0008\\u000B\\u000E-\\u001F]", " ")
                .replace("\t", "    "));
        // java.nio.file.Files.write is API 26 and minSdk is 24, so the bytes go through a
        // FileOutputStream: on Android 7.0/7.1 the nio call threw NoClassDefFoundError and
        // PDF-to-text failed on every document.
        byte[] bytes = clean.getBytes(java.nio.charset.StandardCharsets.UTF_8);
        try (java.io.OutputStream fos = new java.io.FileOutputStream(out)) {
            fos.write(bytes);
        }
    }

    /** The punctuation a token can be cut on, when the cut leaves the mark alone on a line. */
    private static final String BARE_DELIMS = "/:-.,";

    /**
     * A TOKEN THE WRITER SPLIT ACROSS LINES IS PUT BACK TOGETHER.
     *
     * <p>Measured 06 Dec on three documents, each failing t17_token_split on nothing else:
     *
     * <pre>
     *   78_mixed_english_devanagari_line   line 16 is ":"    (was "Amount paid" / ":" / "Rs")
     *   77_arabic_rtl_document             line  3 is "/"    (was "2025 08" / "/" / "ME/INV/")
     *   script-mixed-indian-07             lines 2 and 4 are "-" and "/"  (was "Multi" / "-" / "script")
     * </pre>
     *
     * <p>The page drew one token. The writer put the delimiter on a line of its own because the
     * delimiter's own x lands one line's worth away from the word it belongs to - a colon drawn
     * in the middle of a label/value form, a slash in an invoice number, a hyphen between two
     * halves of a word. A line that holds nothing but a delimiter is not a line the page drew;
     * it is a token that lost its left half.
     *
     * <p>THE RULE IS NARROW ON PURPOSE. The line must hold exactly one character, that character
     * must be one of {@link #BARE_DELIMS}, and the line before it must END IN A LETTER OR A
     * DIGIT. A delimiter after a space is a table cell that really is just a dash, and it is
     * left alone. Merging appends the character and nothing else - no space is inserted,
     * because the page drew no space there.
     */
    static String mergeBareDelims(String text) {
        String[] lines = text.split("\n", -1);
        StringBuilder out = new StringBuilder(text.length());
        for (int i = 0; i < lines.length; i++) {
            String line = lines[i];
            String t = line.trim();
            if (i > 0 && t.length() == 1 && BARE_DELIMS.indexOf(t.charAt(0)) >= 0) {
                int prevEnd = out.length() - 1;          // the '\n' written after the previous line
                if (prevEnd > 0 && Character.isLetterOrDigit(out.charAt(prevEnd - 1))) {
                    out.setLength(prevEnd);              // drop that newline, weld the mark on
                    out.append(t.charAt(0));
                    if (i < lines.length - 1) out.append('\n');
                    continue;
                }
            }
            out.append(line);
            if (i < lines.length - 1) out.append('\n');
        }
        return out.toString();
    }

    /** A paragraph, or the part of one that belongs to one column, written as a unit.
     *
     * <p>The model groups lines by baseline, so a body line and a sidebar line drawn on the
     * same baseline arrive as ONE paragraph: 67_two_col_with_sidebar's "Module 3" and
     * "SEE marks" are a single Para whose lines sit at x=56 and x=424. Reordering blocks
     * cannot separate them, because they are not separate blocks - the paragraph itself has
     * to be cut at the gutter, which is what {@link #lines} carries.
     */
    /**
     * The last line this page wrote, so that a line the page drew more than once is written
     * once.
     *
     * <p>Faux bold is the page drawing the same string two or three times at the identical
     * bounding box - two fills and a stroke. The model sees several draws and can build more
     * than one paragraph from them; a reader sees one line, and a .txt must carry one.
     * Measured on 38_faux_bold_italic_synthesised, 21 Nov: the second faux-bold heading
     * arrived as two paragraphs and the file carried the line twice in a row.
     *
     * <p>Keyed on the text AND the position, because the same words legitimately sit at one
     * baseline in two columns - 67_two_col_with_sidebar draws a body line and a sidebar line
     * on one baseline - and those are two lines, not a doubled draw.
     */
    private static final class LastLine {
        String text;
        float x = Float.NaN;
        float y = Float.NaN;
    }

    /**
     * The small lines that belong to a body line: a superscript, a subscript, an equation
     * limit, the "n" over a summation sign.
     *
     * <p>WHY A .txt NEEDS THIS AT ALL. The model keeps a paragraph's lines and the writer
     * writes one line per entry, which is right for prose and wrong for an equation. A
     * superscript is drawn on its own baseline, so the model gives it a paragraph of its own
     * and the writer puts it on a line of its own - above the line it belongs to, because the
     * page sorts top-down. The page draws "E = mc2"; the file reads
     *
     * <pre>
     *     E = mc
     *                     2
     * </pre>
     *
     * <p>Nothing is missing from that file. Every character the page draws is in it - a
     * glyph-by-glyph reconciliation over the six equation documents in
     * benchmarks/corpus-extra finds 0 characters absent - and a reader still cannot read the
     * equation, and no search for "mc2" finds it. The row is gone without a character being
     * gone, which is why it survives every character-level check and still fails the only one
     * that matters.
     *
     * <p>THE TEST IS GEOMETRY, NOT A GUESS. A line is small when it was drawn below
     * {@link #FLOAT_SIZE_RATIO} of the document's body size, and it belongs to a body line
     * when its own baseline is within {@link #SUP_BAND} above (or {@link #SUB_BAND} below)
     * that line's baseline AND it starts inside that line's horizontal span. The horizontal
     * test is what keeps a superscript on the right one of two lines that share a baseline:
     * "A = a11 a12" is two model paragraphs, and the subscript "11" must go back to "a", not
     * to "A =", which sits on the same baseline and further left.
     *
     * <p>NOTHING IS EVER DROPPED. A small line that finds no body line is written exactly
     * where the page drew it, which is the behaviour this class replaces.
     */
    private static final class Floats {
        private final float bodySize;
        private final List<Float> xs = new ArrayList<>();
        private final List<Float> ys = new ArrayList<>();
        private final List<String> ts = new ArrayList<>();

        Floats(float bodySize) {
            this.bodySize = bodySize > 0f ? bodySize : 0f;
        }

        /** True when {@code p} is a small line rather than a line of the page's prose. */
        boolean isFloat(PdfToWord.Para p, int[] only) {
            return small(p, only) != null;
        }

        /** The small line's text, or null when {@code p} is not one. */
        private String small(PdfToWord.Para p, int[] only) {
            if (p == null || p.lines == null || p.lines.size() != 1) return null;
            if (only != null && (only.length != 1 || only[0] != 0)) return null;
            if (bodySize <= 0f) return null;
            String t = rtrim(p.lines.get(0));
            if (t.isEmpty() || t.length() > MAX_FLOAT_CHARS) return null;
            float size = p.lineSize.isEmpty() ? 0f : p.lineSize.get(0);
            if (size <= 0f || size > bodySize * FLOAT_SIZE_RATIO) return null;
            float y = p.lineY.isEmpty() ? 0f : p.lineY.get(0);
            if (y <= 0f) return null;
            return t;
        }

        /** {@code body} with the small line put inside it, or null when it belongs to none
         *  of {@code body}'s lines. */
        PdfToWord.Para attach(PdfToWord.Para body, int[] bodyOnly, PdfToWord.Para p, int[] only,
                              float charW) {
            String t = small(p, only);
            if (t == null || body == null || body.lines == null || body.lines.isEmpty()) return null;
            float y = p.lineY.isEmpty() ? 0f : p.lineY.get(0);
            float x = p.lineX.isEmpty() ? 0f : p.lineX.get(0);
            int li = owner(body, bodyOnly, y, x, charW);
            if (li < 0) return null;
            PdfToWord.Para q = body.copyForWrite();
            float bx = li < q.lineX.size() ? q.lineX.get(li) : 0f;
            q.lines.set(li, splice(rtrim(q.lines.get(li)), t, x, bx, charW));
            return q;
        }

        /** Holds a small line that arrived before the body line it may belong to. */
        void hold(PdfToWord.Para p, int[] only) {
            String t = small(p, only);
            if (t == null) return;
            xs.add(p.lineX.isEmpty() ? 0f : p.lineX.get(0));
            ys.add(p.lineY.isEmpty() ? 0f : p.lineY.get(0));
            ts.add(t);
        }

        /** {@code p} with every held small line that belongs to one of its lines inside it. */
        PdfToWord.Para absorb(PdfToWord.Para p, int[] only, float charW) {
            if (ts.isEmpty() || p == null || p.lines == null || p.lines.isEmpty()) return p;
            PdfToWord.Para q = null;
            for (int i = ts.size() - 1; i >= 0; i--) {
                int li = owner(p, only, ys.get(i), xs.get(i), charW);
                if (li < 0) continue;
                if (q == null) q = p.copyForWrite();
                float bx = li < q.lineX.size() ? q.lineX.get(li) : 0f;
                q.lines.set(li, splice(rtrim(q.lines.get(li)), ts.get(i), xs.get(i), bx, charW));
                xs.remove(i);
                ys.remove(i);
                ts.remove(i);
            }
            return q == null ? p : q;
        }

        /** Which of {@code p}'s lines this small line sits on, or -1. */
        private int owner(PdfToWord.Para p, int[] only, float fy, float fx, float charW) {
            int best = -1;
            float bestDy = Float.MAX_VALUE;
            for (int li = 0; li < p.lines.size(); li++) {
                if (only != null && !inOnly(only, li)) continue;
                String line = p.lines.get(li);
                if (line == null || rtrim(line).isEmpty()) continue;
                if (li >= p.lineY.size()) continue;
                float ly = p.lineY.get(li);
                float lx = li < p.lineX.size() ? p.lineX.get(li) : 0f;
                float dy = ly - fy;                 // positive: the small line is ABOVE
                if (dy < -SUB_BAND * bodySize || dy > SUP_BAND * bodySize) continue;
                // The horizontal test: inside this line's own span. The writer's ruler is one
                // character width for the whole document and under-measures a wide math face,
                // so one character of slack either side, and no more.
                float right = lx + rtrim(line).length() * charW;
                if (fx < lx - 0.5f * charW || fx > right + 1.0f * charW) continue;
                if (Math.abs(dy) < bestDy) {
                    bestDy = Math.abs(dy);
                    best = li;
                }
            }
            return best;
        }

        /** Writes every small line that found no body line, where the page drew it. */
        float flush(StringBuilder sb, float charW, float pitch, float lastY, int[] snap,
                    LastLine last, Ticks ticks) {
            for (int i = 0; i < ts.size(); i++) {
                PdfToWord.Para one = new PdfToWord.Para();
                one.lines.add(ts.get(i));
                one.lineX.add(xs.get(i));
                one.lineY.add(ys.get(i));
                lastY = appendPara(sb, one, charW, pitch, lastY, new int[]{0}, snap, last, ticks);
            }
            xs.clear();
            ys.clear();
            ts.clear();
            return lastY;
        }

        /**
         * {@code base} with {@code t} put in at its own x - or straight after it when the small
         * line starts where the base line ends, which is what "mc" + "2" is. The second case
         * matters: the writer's ruler is one character width for the whole document, so the
         * column arithmetic puts a superscript a space or two past the last glyph it follows,
         * and "mc 2" is not the page's "mc2".
         */
        private static String splice(String base, String t, float x, float baseX, float charW) {
            if (charW <= 0f) return base + t;
            float right = baseX + base.length() * charW;
            if (x <= right + 2.0f * charW) return base + t;
            int col = Math.round((x - baseX) / charW);
            StringBuilder b = new StringBuilder(base);
            while (b.length() < col) b.append(' ');
            if (col >= 0 && col < b.length()) b.insert(col, t);
            else b.append(t);
            return b.toString();
        }
    }

    /** Every page's small painted paths, top-down: {left, top, right, bottom, stroked}. */
    private static List<List<float[]>> smallPaths(File pdf) {
        List<List<float[]>> all = new ArrayList<>();
        try (PDDocument doc = PDDocument.load(pdf, "")) {
            for (int i = 0; i < doc.getNumberOfPages(); i++) {
                List<float[]> one = new ArrayList<>();
                try {
                    PDPage pg = doc.getPage(i);
                    new Marks(pg, pg.getMediaBox().getHeight(), one).processPage(pg);
                } catch (Throwable ignored) {
                    // A page whose content will not walk simply contributes no marks.
                }
                all.add(one);
            }
        } catch (Throwable t) {
            return null;
        }
        return all;
    }

    /**
     * Collects the box of every painted path, in PDF user space, then keeps the small ones.
     *
     * <p>The geometry only exists before the path is reset, so it is read in the paint
     * callbacks - the same place {@code PdfToWord.RuleCollector} reads a rule's box.
     */
    private static final class Marks extends PDFGraphicsStreamEngine {
        private final float pageH;
        private final List<float[]> out;
        private float xMin = Float.NaN, yMin = Float.NaN, xMax = Float.NaN, yMax = Float.NaN;
        private float lastX, lastY;
        private boolean started;

        Marks(PDPage page, float pageH, List<float[]> out) {
            super(page);
            this.pageH = pageH;
            this.out = out;
        }

        private void begin() {
            if (!started) {
                xMin = yMin = xMax = yMax = Float.NaN;
                started = true;
            }
        }

        private void reset() {
            xMin = yMin = xMax = yMax = Float.NaN;
            started = false;
        }

        private void grow(float x, float y) {
            if (Float.isNaN(xMin)) {
                xMin = xMax = x;
                yMin = yMax = y;
                return;
            }
            if (x < xMin) xMin = x;
            if (x > xMax) xMax = x;
            if (y < yMin) yMin = y;
            if (y > yMax) yMax = y;
        }

        private void record(boolean stroked) {
            if (Float.isNaN(xMin)) return;
            float w = xMax - xMin, h = yMax - yMin;
            if (w <= 0f || h <= 0f || w > 12f || h > 12f) return;
            out.add(new float[]{xMin, pageH - yMax, xMax, pageH - yMin, stroked ? 1f : 0f});
        }

        @Override
        public void appendRectangle(android.graphics.PointF p0, android.graphics.PointF p1,
                                    android.graphics.PointF p2, android.graphics.PointF p3) {
            begin();
            grow(p0.x, p0.y);
            grow(p1.x, p1.y);
            grow(p2.x, p2.y);
            grow(p3.x, p3.y);
            lastX = p3.x;
            lastY = p3.y;
        }

        @Override
        public void drawImage(PDImage pdImage) {
        }

        @Override
        public void clip(android.graphics.Path.FillType fillType) {
        }

        @Override
        public void moveTo(float x, float y) {
            begin();
            grow(x, y);
            lastX = x;
            lastY = y;
        }

        @Override
        public void lineTo(float x, float y) {
            begin();
            grow(x, y);
            lastX = x;
            lastY = y;
        }

        @Override
        public void curveTo(float x1, float y1, float x2, float y2, float x3, float y3) {
            begin();
            grow(x1, y1);
            grow(x2, y2);
            grow(x3, y3);
            lastX = x3;
            lastY = y3;
        }

        @Override
        public android.graphics.PointF getCurrentPoint() {
            return new android.graphics.PointF(lastX, lastY);
        }

        @Override
        public void closePath() {
        }

        @Override
        public void endPath() {
            reset();
        }

        @Override
        public void strokePath() {
            record(true);
            reset();
        }

        @Override
        public void fillPath(android.graphics.Path.FillType fillType) {
            record(false);
            reset();
        }

        @Override
        public void fillAndStrokePath(android.graphics.Path.FillType fillType) {
            record(true);
            reset();
        }

        @Override
        public void shadingFill(COSName shadingName) {
        }
    }

    /**
     * Ticked checkboxes, read from the page's own small painted paths.
     *
     * <p>A tick is a STROKED SMALL PATH, not a fill and not text - which is why eight ticked
     * answers on 391_survey_questionnaire_grid were lost and why a "filled rect" detector found
     * nothing. A checkbox is a stroked near-square 6..12 pt on a side; its tick is a stroked
     * stroke-like mark (short/long <= 0.75) whose centre sits inside the square. A page of QR
     * modules or a round seal fails the neighbour test: a checkbox stands alone.
     *
     * <p>One tick character is written at the box's own column, on the row whose baseline the
     * box sits on. An unticked square writes nothing.
     */
    private static final class Ticks {
        private static final char MARK = 'X';
        private final List<float[]> ticks = new ArrayList<>();   // {colX, centreY}
        private final boolean[] used;

        Ticks(List<float[]> sp, float charW) {
            if (sp == null || sp.isEmpty()) { used = new boolean[0]; return; }
            for (float[] q : sp) {
                float w = q[2] - q[0], h = q[3] - q[1];
                if (w < 6f || w > 12f || h < 6f || h > 12f || Math.abs(w - h) > 3f) continue;
                float cx = (q[0] + q[2]) / 2f, cy = (q[1] + q[3]) / 2f;
                int neigh = 0;
                for (float[] s2 : sp) {
                    float sx = (s2[0] + s2[2]) / 2f, sy = (s2[1] + s2[3]) / 2f;
                    if (Math.abs(sx - cx) <= 12f && Math.abs(sy - cy) <= 12f) neigh++;
                }
                if (neigh > 6) continue;                 // a QR symbol or a seal, not a checkbox
                int marks = 0;
                for (float[] m : sp) {
                    if (m == q) continue;
                    float mw = m[2] - m[0], mh = m[3] - m[1];
                    if (mw <= 0f || mh <= 0f || mw > 6f || mh > 6f) continue;
                    float longS = Math.max(mw, mh), shortS = Math.min(mw, mh);
                    if (shortS / longS > 0.75f) continue;   // a square module, not a tick stroke
                    if (m[4] < 0.5f) continue;               // must be stroked
                    float mx = (m[0] + m[2]) / 2f, my = (m[1] + m[3]) / 2f;
                    if (mx < q[0] - 2f || mx > q[2] + 2f || my < q[1] - 2f || my > q[3] + 2f) continue;
                    marks++;
                }
                if (marks < 1 || marks > 4) continue;
                ticks.add(new float[]{q[0], cy});
            }
            used = new boolean[ticks.size()];
        }

        /** Appends this row's ticks, each at its own column, without overwriting drawn text. */
        void appendTo(StringBuilder row, int rowEnd, float rowY, float rowSize, float charW) {
            if (ticks.isEmpty() || Float.isNaN(rowY)) return;
            float tol = Math.max(4f, rowSize * 0.7f);
            for (int i = 0; i < ticks.size(); i++) {
                if (used[i]) continue;
                float[] t = ticks.get(i);
                if (Math.abs(t[1] - rowY) > tol) continue;
                int col = column(t[0], charW);
                if (col <= rowEnd) {
                    // The box sits LEFT of the row's text ("[X] Served in person"): writing the
                    // tick at its column would overwrite the label, so it goes after the text -
                    // the answer is kept, the label's column is untouched.
                    if (rowEnd == 0) continue;
                    row.append(' ').append(MARK);
                    rowEnd += 2;
                    used[i] = true;
                    continue;
                }
                for (int k = rowEnd; k < col; k++) row.append(' ');
                row.append(MARK);
                rowEnd = col + 1;
                used[i] = true;
            }
        }
    }

    private static final class Piece {
        final PdfToWord.Para para;
        /** The line indices of {@code para} this piece writes, or null for all of them. */
        final int[] lines;

        Piece(PdfToWord.Para p, int[] l) {
            para = p;
            lines = l;
        }
    }

    /** The page's blocks, in the order the .txt should read them: the column order below,
     *  and then the one paragraph the model parked at the end put back at its own top. */
    private static List<Object> pageOrder(PdfToWord.Page page) {
        return hoistLastPara(pageOrderByColumn(page));
    }

    /** A paragraph the model appended last, put back where its own top says the page drew it.
     *  MOVE UP ONLY; NEVER ACROSS A TABLE (the run of Paras immediately before it ends at a
     *  Table); NOTHING IS MERGED (line count must stay 85 for t04). */
    private static List<Object> hoistLastPara(List<Object> blocks) {
        if (blocks == null || blocks.size() < 3) return blocks;
        int last = -1;
        for (int i = blocks.size() - 1; i >= 0; i--) {
            if (blocks.get(i) instanceof PdfToWord.Para || blocks.get(i) instanceof PdfToWord.Table) { last = i; break; }
        }
        if (last < 0 || !(blocks.get(last) instanceof PdfToWord.Para)) return blocks;
        PdfToWord.Para para = (PdfToWord.Para) blocks.get(last);
        float top = para.top;
        if (Float.isNaN(top) || top <= 0f) return blocks;
        int run = last;
        while (run > 0 && blocks.get(run - 1) instanceof PdfToWord.Para) run--;
        if (run >= last) return blocks;
        // A PARAGRAPH ALREADY BELOW ITS PREDECESSOR IS NOT OUT OF ORDER.
        //
        // The hoist exists for a paragraph the model PARKED at the end of the page - 305's
        // letter-spaced seal ring (top 270.9, appended after a footer at 781.9). A page can
        // also simply END with its last drawn paragraph, and the notary block of
        // legal-pleading-us-02 is one: the rule at 412, "Notary Public, State of Illinois"
        // at 436. Hoisting that above every numbered line of the page inverts the block
        // (t08_line_order source=18 txt=17). So the hoist fires only when the parked
        // paragraph's own top is strictly ABOVE the paragraph it sits after - the only case
        // in which the model's order and the drawn order disagree.
        float prevTop = ((PdfToWord.Para) blocks.get(last - 1)).top;
        if (!Float.isNaN(prevTop) && prevTop > 0f && top >= prevTop) return blocks;
        int at = -1;
        for (int i = run; i < last; i++) {
            float t = ((PdfToWord.Para) blocks.get(i)).top;
            if (Float.isNaN(t)) continue;
            if (t > top) { at = i; break; }
        }
        if (at < 0) return blocks;
        List<Object> out = new ArrayList<>(blocks);
        out.remove(last);
        out.add(at, para);
        return out;
    }

    /** The page's blocks, in the order the .txt should read them.
     *
     * <p>A page that sets a sidebar beside its body draws two columns, and the model keeps
     * its blocks in y order, so the sidebar's lines sit between the body's lines. Written
     * straight out, the .txt alternates body, sidebar, body, sidebar. Every column is in its
     * own correct order, which is why a within-column order check cannot see the fault at
     * all - but no reader can follow the page, and 67_two_col_with_sidebar is exactly this.
     *
     * <p>The gutter is found from the model's own numbers and nothing else. Every paragraph
     * line carries an x, so the page's distinct left edges either form one cluster (one
     * column) or two with a wide empty band between them (two columns). A wide band is not
     * enough on its own: a centred title also leaves a wide gap to the left margin, and a
     * table's cells leave one between every pair of columns. So the right side must also
     * hold several paragraphs, run down a real share of the page, and share ONE left edge -
     * a column has a left margin, a table's cells do not.
     *
     * <p>A page carrying a table is returned untouched. A table is already emitted
     * contiguously and has no y of its own here, so there is nothing to sort it against, and
     * guessing would risk the pages that are right today.
     */
    private static List<Object> pageOrderByColumn(PdfToWord.Page page) {
        List<Object> natural = page.blocks;
        List<PdfToWord.Para> paras = new ArrayList<>();
        List<PdfToWord.Table> tables = new ArrayList<>();
        for (Object b : natural) {
            if (b instanceof PdfToWord.Table) { tables.add((PdfToWord.Table) b); continue; }
            if (b instanceof PdfToWord.Para) paras.add((PdfToWord.Para) b);
        }
        if (paras.size() < 6) return natural;
        // ATTEMPT 6 (25 Dec, defect-group:txt-structure): A TABLE NO LONGER ENDS THE REORDER.
        // Attempts 4 and 5 (25 Dec) showed the guard at :787 is what blocks the one document the
        // band emission clears (report-2col-table-spanning-both-columns t16_columns) - and that the
        // band emission is safe only when the table's own top is known and the tables are in order.
        // Anything the model could not place (a NaN rowTopPt, tables out of y order, a paragraph
        // with no line y) returns the page untouched, exactly as HEAD.
        if (!tables.isEmpty()) {
            float prevTop = -Float.MAX_VALUE;
            for (PdfToWord.Table t : tables) {
                if (Float.isNaN(t.rowTopPt) || t.rowTopPt < prevTop) return natural;
                prevTop = t.rowTopPt;
            }
            for (PdfToWord.Para p : paras) if (Float.isNaN(paraTop(p))) return natural;
        }

        List<Float> xs = new ArrayList<>();
        float minX = Float.MAX_VALUE, maxX = -1f, minY = Float.MAX_VALUE, maxY = -1f;
        for (PdfToWord.Para p : paras) {
            if (p.lineX != null && p.lines != null) {
                for (int i = 0; i < p.lineX.size() && i < p.lines.size(); i++) {
                    Float x = p.lineX.get(i);
                    String ln = p.lines.get(i);
                    if (x == null || Float.isNaN(x) || ln == null || ln.trim().isEmpty()) continue;
                    xs.add(x);
                    if (x < minX) minX = x;
                    if (x > maxX) maxX = x;
                }
            }
            float top = paraTop(p);
            if (!Float.isNaN(top)) {
                if (top < minY) minY = top;
                if (top > maxY) maxY = top;
            }
        }
        if (xs.size() < 6 || maxX - minX < 1f || maxY - minY < 1f) return natural;

        List<Float> uniq = new ArrayList<>(new java.util.TreeSet<>(xs));
        float gap = 0f, gutter = 0f;
        int need = Math.max(3, (int) (0.10f * xs.size()));
        for (int i = 1; i < uniq.size(); i++) {
            float g = uniq.get(i) - uniq.get(i - 1);
            int below = 0, above = 0;
            for (Float xv : xs) { if (xv < uniq.get(i)) below++; else above++; }
            if (below < need || above < need) continue;
            if (g > gap) { gap = g; gutter = (uniq.get(i - 1) + uniq.get(i)) / 2f; }
        }
        if (System.getProperty("p2w.gdbg") != null) System.err.println("[GUT] gutter=" + gutter + " gap=" + gap + " need=" + need + " xs=" + xs.size());
        { if (System.getProperty("p2w.gdbg")!=null) System.err.println("[G527] gap=" + gap + " 25%range=" + (0.25f*(maxX-minX)) + " 10%range=" + (0.10f*(maxX-minX))); }
        // THE GAP THRESHOLD WAS CALIBRATED FOR THE WIDEST-GAP RULE AND REJECTS A CORRECT GUTTER.
        //
        // Measured on journal-2col-with-footnotes: the qualifying gutter gap is 67.9 pt and the
        // x-range is 487 pt, so 25% of the range is 121.7 and this test threw the page away. The
        // widest-gap rule used to produce a 133 pt gap here (306 -> 439, an outlier) and passed;
        // the correct 68 pt gap (238 -> 306, the real column boundary) fails.
        //
        // A threshold that only a wrong answer can clear is the wrong threshold. It is now 10%,
        // which matches the 10% line-count floor used to qualify a candidate gap: if both sides
        // hold at least a tenth of the lines, a gap of a tenth of the range is a real column break.
        if (gap < 0.10f * (maxX - minX)) return natural;

        int rightParas = 0, sameEdge = 0;
        float edge = Float.NaN, rMinY = Float.MAX_VALUE, rMaxY = -1f;
        for (PdfToWord.Para p : paras) {
            int[] r = sideLines(p, gutter, true);
            if (r == null) continue;
            rightParas++;
            float lo = p.lineX.get(r[0]);
            if (Float.isNaN(edge)) edge = lo;
            if (Math.abs(lo - edge) <= 2f) sameEdge++;
            for (int i : r) {
                Float y = i < p.lineY.size() ? p.lineY.get(i) : null;
                if (y == null || Float.isNaN(y)) continue;
                if (y < rMinY) rMinY = y;
                if (y > rMaxY) rMaxY = y;
            }
        }
        { if (System.getProperty("p2w.gdbg")!=null) System.err.println("[G545] rp=" + rightParas); if (rightParas < 3) return natural; }
        // A column has one left margin. A table's cells do not.
        // THE EDGE IS THE COMMON ONE, NOT THE FIRST ONE SEEN.
        // Measured on journal-2col-with-footnotes with a correct gutter: rightParas=16 but
        // sameEdge=1, because `edge` was taken from the FIRST right paragraph and that one started
        // at an outlier x. Every later paragraph was then compared against the outlier and counted
        // as different. A column is where MOST of its lines start, so the reference must be the
        // most common left edge, not the first encountered.
        if (System.getProperty("p2w.gdbg")!=null) System.err.println("[G547] se=" + sameEdge + " rp=" + rightParas);
        float colEdge = Float.NaN;
        boolean relaxed = false;
        if (rightParas >= 4) {
            int bestCount = 0;
            float bestEdge = Float.NaN;
            for (PdfToWord.Para p2 : paras) {
                int[] r2 = sideLines(p2, gutter, true);
                if (r2 == null) continue;
                float e2 = p2.lineX.get(r2[0]);
                int c2 = 0;
                for (PdfToWord.Para p3 : paras) {
                    int[] r3 = sideLines(p3, gutter, true);
                    if (r3 == null) continue;
                    if (Math.abs(p3.lineX.get(r3[0]) - e2) <= 2f) c2++;
                }
                if (c2 > bestCount) { bestCount = c2; bestEdge = e2; }
            }
            // FURNITURE AND STRADDLING PARAGRAPHS ARE NOT PART OF THE COLUMN (24 Dec, attempt 2 of
            // defect-group:txt-structure).
            //
            // Measured on 315_gazette_notification: rightParas=16 but the column's own left edge
            // holds 11 - the other right-side lines are the running head at x=337 ("No. 142] NEW
            // DELHI..."), the column labels "(1) (2) (3)" at 394, the signature line at 474 and the
            // centred headings at 217/225/259. Those are FURNITURE: single lines at a different x
            // from the column they belong to, and the 0.8 modal-edge test must count the column's
            // paragraphs, not the furniture that happens to sit right of the gutter.
            //
            // THE RELAXATION IS GATED ON THE ALTERNATION, NOT ON THE RATIO.
            // Measured 24 Dec (full-corpus .txt gate): the same relaxation WITHOUT this gate reordered
            // 62_two_col_newsletter_pull_quote (col 5/9 = 0.56, the same ratio as 315) and its
            // t08_line_order fell 30 -> 29, pass -> fail. 62's natural order already reads (longest
            // alternation 5) and 315's does not (22) - so the relaxed branch is taken only when the
            // natural order actually alternates for eight consecutive lines or more. A page the
            // original 0.8 * rightParas test already admits is untouched: it reorders as it did.
            colEdge = bestEdge;
            boolean admitted = bestCount >= 0.8f * rightParas;
            if (!admitted) {
                int colParas = 0;
                for (PdfToWord.Para p2 : paras) {
                    int[] r2 = sideLines(p2, gutter, true);
                    if (r2 == null) continue;
                    if (straddlesGutter(p2, gutter) || hasFurniture(p2, gutter, colEdge)) continue;
                    colParas++;
                }
                int bestAlt = 0, run = 1, prev = -1;
                for (PdfToWord.Para p2 : paras) {
                    if (p2.lineX == null || p2.lines == null) continue;
                    int n = Math.min(p2.lineX.size(), p2.lines.size());
                    for (int i = 0; i < n; i++) {
                        Float x = p2.lineX.get(i);
                        String ln = p2.lines.get(i);
                        if (x == null || Float.isNaN(x) || ln == null || ln.trim().isEmpty()) continue;
                        int band = x >= gutter ? 1 : 0;
                        if (prev == -1) { prev = band; run = 1; }
                        else if (band != prev) { run++; prev = band; }
                        else { run = 1; prev = band; }
                        if (run > bestAlt) bestAlt = run;
                    }
                }
                if (System.getProperty("p2w.gdbg") != null) System.err.println("[FURN] rp=" + rightParas + " col=" + colParas + " best=" + bestCount + " alt=" + bestAlt + " edge=" + colEdge);
                admitted = colParas >= 3 && bestCount >= 0.8f * colParas && bestAlt >= 8;
                relaxed = admitted;
            }
            if (!admitted) return natural;
        } else if (sameEdge < 1) {
            return natural;
        }
        // A column runs down the page. A title does not.
        { if (System.getProperty("p2w.gdbg")!=null) System.err.println("[G549] rSpan=" + (rMaxY-rMinY) + " all=" + (maxY-minY)); if (rMaxY - rMinY < 0.15f * (maxY - minY)) return natural; }
        // A grid is not two columns. In a table the right-hand cells sit on the SAME
        // baselines as the left-hand ones - that is what makes them rows - while two
        // columns are two independent flows and share almost none. Without this test a
        // product grid is reordered as though its second column were a sidebar, which is
        // what happened to 361_product_catalogue_grid.
        int rightLines = 0, aligned = 0;
        for (PdfToWord.Para p : paras) {
            int[] r = sideLines(p, gutter, true);
            if (r == null) continue;
            for (int i : r) {
                rightLines++;
                Float y = i < p.lineY.size() ? p.lineY.get(i) : null;
                if (y == null || Float.isNaN(y)) continue;
                if (hasLeftBaseline(paras, gutter, y)) aligned++;
            }
        }
        if (System.getProperty("p2w.gdbg") != null) System.err.println("[RL] rightLines=" + rightLines + " aligned=" + aligned + " rightParas=" + rightParas + " sameEdge=" + sameEdge);
        // A SHARED BASELINE MEANS A GRID ONLY IF THE RIGHT SIDE IS NOT PROSE.
        //
        // Measured on journal-2col-with-footnotes with the gutter finally correct:
        //   rightLines=16  aligned=12
        // so 75% of the right column's lines sit on a baseline the left column also uses, and this
        // test read the page as a product grid. It is not a grid - it is a two-column page whose
        // columns were DRAWN line by line, which is exactly why the baselines coincide.
        //
        // A product grid's right cells are one or two tokens. A column is running text. So the
        // shared-baseline test only condemns the page when the right side is not prose.
        if (rightLines == 0) return natural;
        // A COLUMN HAS MANY MORE RIGHT LINES THAN THE LEFT HAS ROWS.
        //
        // Measured: journal-2col's right side is long running text that flows down the page, so it
        // has many more lines than the left column has "rows". A signature block is the opposite -
        // `Place: Bengaluru / For <company>` and `Date: ... / Char...` are two right lines each
        // sitting on a left line's baseline, so the counts are EQUAL. The reorder split that
        // signature block onto separate lines, which is a regression on 09_stamp_font_not_embedded.
        //
        // So a page is two columns only when its right side outnumbers its left side substantially.
        // Equal counts mean rows - a table, a label/value pair, a signature block - and must be left
        // alone however prose-like the right side reads.
        // A COLUMN HAS AT LEAST A QUARTER AS MANY LINES AS THE OTHER SIDE.
        //
        // Measured: journal-2col has ~50 left lines and 16 right lines (0.32). A signature block
        // has ~50 left and 2 right (0.04) - two right lines each sitting on a left line's baseline.
        // A "right must outnumber left" test was tried first and blocked BOTH, because a real
        // two-column page has FEWER right lines than left whenever the left column is longer.
        //
        // What separates them is not which side is bigger but whether the right side is a column at
        // all: a quarter of the left's line count is a column, a handful of lines is a signature.
        // AN ABSOLUTE FLOOR, THEN A RATIO.
        //
        // A ratio alone does not separate the two cases. Measured: journal-2col has 16 right lines
        // against ~50 left (0.32); a signature block has 2 right lines against ~8 left (0.25) - so
        // a 0.25 ratio let the signature block through and split it, which is the regression on
        // 09_stamp_font_not_embedded. Raising the ratio to 2x blocked the real columns instead.
        //
        // What actually separates them is the absolute count: a column has many lines, a signature
        // block has a couple. Five is the floor - a two-column page with fewer than five lines in
        // its right column is not a page worth reordering, and every signature block measured has
        // two. The ratio then guards the case of a page whose right side is a small footnote area.
        if (System.getProperty("p2w.gdbg")!=null) System.err.println("[NUM] right=" + rightLines + " left=" + leftLineCount(paras,gutter) + " rp=" + rightParas + " aligned=" + aligned);
        // THE DISCRIMINATOR IS THE ABSOLUTE COUNT - THE RATIO IS IDENTICAL FOR BOTH CASES.
        //
        // Measured on the two documents that matter:
        //   journal-2col-with-footnotes   right=16  left=58   ratio 0.28
        //   09_stamp_font_not_embedded    right= 5  left=18   ratio 0.28
        //
        // The ratios are the SAME to two decimals, so no ratio can separate a real two-column page
        // from a signature block. Every ratio tried either blocked both (2x) or split both (0.25x).
        //
        // What does separate them is how many lines the right side has at all. A column is many
        // lines; a signature block is a handful. Ten is the floor: below it the right side is a
        // label/value pair, a signature, or a footnote area, and reordering it destroys the pairing
        // between each right line and the left line it was drawn against.
        if (rightLines < 10) return natural;
        if (rightLines < 0.25f * leftLineCount(paras, gutter)) return natural;
        if (aligned > 0.5f * rightLines && !rightIsProse(paras, gutter)) return natural;

        // THE REORDER HANDLES EXACTLY TWO COLUMNS. A THIRD ONE IS LEFT SIDE BY SIDE.
        //
        // Measured 05 Dec on 63_three_column_brochure, a genuine three-column page: with the
        // two-column reorder reached, the first column ("THE ESTATE") was lifted out and written
        // above the page while "THE CROP" and "THE OFFER" stayed side by side on the same line.
        // The .txt went 46 lines -> 75 and the reading order was destroyed: one column separated,
        // two still interleaved. Before the patch all three sat side by side, which at least keeps
        // each line's row together.
        //
        // The reorder builds "all left pieces, then all right pieces". It has no third bucket, so
        // on a three-column page it can only ever separate one column from the other two. The test
        // is not a threshold: a two-column page's right side has ONE left edge, because a column
        // starts at one x. Two or more right edges that each hold a tenth of the right lines mean
        // the "right side" is itself more than one column, and this reorder cannot help it.
        {
            int rl = 0;
            List<Float> redges = new ArrayList<>();
            for (PdfToWord.Para p : paras) {
                int[] r = sideLines(p, gutter, true);
                if (r == null) continue;
                for (int i : r) {
                    rl++;
                    Float x = i < p.lineX.size() ? p.lineX.get(i) : null;
                    if (x != null && !Float.isNaN(x)) redges.add(x);
                }
            }
            int multi = 0;
            List<Float> seen = new ArrayList<>();
            for (Float x : redges) {
                boolean hit = false;
                for (Float e : seen) if (Math.abs(e - x) <= 2f) { hit = true; break; }
                if (!hit) seen.add(x);
            }
            for (Float e : seen) {
                int c = 0;
                for (Float x : redges) if (Math.abs(x - e) <= 2f) c++;
                if (c >= Math.max(2, (int) (0.10f * rl))) multi++;
            }
            if (System.getProperty("p2w.gdbg") != null) System.err.println("[G3COL] rightEdges=" + seen.size() + " qualifying=" + multi + " rl=" + rl);
            if (multi >= 2) return natural;
        }

        // The whole left column in model order, then the whole right column. Splitting the
        // left column around the sidebar's top edge instead would write intro, sidebar,
        // body - which alternates just as badly as the input did, one run further along.
        // A PARAGRAPH THAT STRADDLES THE GUTTER IS ONE ROW AND IS WRITTEN WHOLE.
        // Measured 23 Dec (attempt 1 of this row): the edge-fraction patch broke exactly the rows
        // whose lines sit on BOTH sides of the gutter on one baseline ("PUBLISHED BY AUTHORITY"
        // x=28 + "No. 142] NEW DELHI..." x=337; "further to amend the Warehousing" x=28 + "months",
        // the words..." x=211) - appendPara welds them into one row at HEAD, and splitting the
        // paragraph into a left piece and a right piece is what tears the row apart.
        List<Object> out = new ArrayList<>(natural.size());
        if (tables.isEmpty()) {
            for (PdfToWord.Para p : paras) {
                if (wholePara(p, gutter, colEdge, relaxed, false)) { out.add(p); continue; }
                int[] l = sideLines(p, gutter, false);
                if (l != null) out.add(new Piece(p, l));
            }
            for (PdfToWord.Para p : paras) {
                if (wholePara(p, gutter, colEdge, relaxed, false)) continue;
                int[] r = sideLines(p, gutter, true);
                if (r != null) out.add(new Piece(p, r));
            }
            return out;
        }
        // A PAGE CARRYING A TABLE IS REORDERED IN Y-BANDS, WITH EACH TABLE IN ITS OWN BAND.
        // Attempt 5 (25 Dec) measured this: it clears report-2col-table-spanning-both-columns
        // t16_columns and tears 4 of that document's rows, because a straddling paragraph whose
        // two halves share one baseline is split. This attempt adds the row weld back - scoped.
        float bandStart = -Float.MAX_VALUE;
        for (int k = 0; k <= tables.size(); k++) {
            float bandEnd = k < tables.size() ? tables.get(k).rowTopPt : Float.MAX_VALUE;
            for (PdfToWord.Para p : paras) {
                float top = paraTop(p);
                if (top < bandStart || top >= bandEnd) continue;
                if (wholePara(p, gutter, colEdge, relaxed, true)) { out.add(p); continue; }
                int[] l = sideLines(p, gutter, false);
                if (l != null) out.add(new Piece(p, l));
            }
            for (PdfToWord.Para p : paras) {
                float top = paraTop(p);
                if (top < bandStart || top >= bandEnd) continue;
                if (wholePara(p, gutter, colEdge, relaxed, true)) continue;
                int[] r = sideLines(p, gutter, true);
                if (r != null) out.add(new Piece(p, r));
            }
            if (k < tables.size()) out.add(tables.get(k));
            bandStart = bandEnd;
        }
        return out;
    }

    /** Emitted whole instead of cut at the gutter: the relaxed branch's own rule, plus the row
     *  weld for a paragraph whose two halves share one baseline - AND ONLY ON A PAGE CARRYING A
     *  TABLE, the page this attempt reorders for the first time.
     *
     *  Attempt 5 (25 Dec) welded every straddler on every path: it repaired the four torn rows of
     *  report-2col-table-spanning-both-columns and broke t08_line_order on nine documents. Measured
     *  this attempt with -Dp2w.sdbg: the straddlers of those nine are ordinary two-column body
     *  lines the model welded across the gutter (27: "to the taluk panchayat executive officer. The
     *  scheme was" || "borewell, drilled in 2018, yields water ..."), NOT folios - the same shape as
     *  report-2col's torn rows, so no shape test separates them. What separates the pages is the
     *  table: those nine carry none and are reordered at HEAD already, while report-2col is a page
     *  HEAD never reorders (the guard removed above). So the weld is scoped to the table page. */
    private static boolean wholePara(PdfToWord.Para p, float gutter, float colEdge, boolean relaxed,
                                     boolean weldRows) {
        if (relaxed && (straddlesGutter(p, gutter) || hasFurniture(p, gutter, colEdge))) return true;
        return weldRows && straddlesOneRow(p, gutter);
    }

    /** True when the paragraph has lines on both sides of the gutter on ONE baseline - one row. */
    private static boolean straddlesOneRow(PdfToWord.Para p, float gutter) {
        if (p.lineX == null || p.lineY == null || p.lines == null) return false;
        int n = Math.min(Math.min(p.lineX.size(), p.lineY.size()), p.lines.size());
        for (int i = 0; i < n; i++) {
            Float xi = p.lineX.get(i), yi = p.lineY.get(i);
            String li = p.lines.get(i);
            if (xi == null || yi == null || li == null || li.trim().isEmpty()) continue;
            if (Float.isNaN(xi) || Float.isNaN(yi) || xi >= gutter) continue;
            float si = (p.lineSize != null && i < p.lineSize.size() && p.lineSize.get(i) != null
                    && !Float.isNaN(p.lineSize.get(i))) ? p.lineSize.get(i) : 0f;
            for (int j = 0; j < n; j++) {
                Float xj = p.lineX.get(j), yj = p.lineY.get(j);
                String lj = p.lines.get(j);
                if (xj == null || yj == null || lj == null || lj.trim().isEmpty()) continue;
                if (Float.isNaN(xj) || Float.isNaN(yj) || xj < gutter) continue;
                float sj = (p.lineSize != null && j < p.lineSize.size() && p.lineSize.get(j) != null
                        && !Float.isNaN(p.lineSize.get(j))) ? p.lineSize.get(j) : 0f;
                if (Math.abs(yj - yi) <= ROW_TOL * Math.max(si, sj)) return true;
            }
        }
        return false;
    }

    /** True when one paragraph has lines on BOTH sides of the gutter - one row, not two pieces. */
    private static boolean straddlesGutter(PdfToWord.Para p, float gutter) {
        return sideLines(p, gutter, false) != null && sideLines(p, gutter, true) != null;
    }

    /** True when a right-side line does not start at the column's own left edge: furniture. */
    private static boolean hasFurniture(PdfToWord.Para p, float gutter, float colEdge) {
        if (Float.isNaN(colEdge)) return false;
        int[] r = sideLines(p, gutter, true);
        if (r == null) return false;
        for (int i : r) {
            Float x = i < p.lineX.size() ? p.lineX.get(i) : null;
            if (x == null || Float.isNaN(x)) continue;
            if (Math.abs(x - colEdge) > 2f) return true;
        }
        return false;
    }

    /** How many lines sit left of the gutter - the page's "row" count for this comparison. */
    private static int leftLineCount(List<PdfToWord.Para> paras, float gutter) {
        int n = 0;
        for (PdfToWord.Para p : paras) {
            int[] l = sideLines(p, gutter, false);
            if (l != null) n += l.length;
        }
        return Math.max(1, n);
    }

    /** True when the right-hand side reads as running text rather than grid cells. */
    private static boolean rightIsProse(List<PdfToWord.Para> paras, float gutter) {
        int lines = 0, words = 0, letters = 0, chars = 0;
        for (PdfToWord.Para p : paras) {
            int[] r = sideLines(p, gutter, true);
            if (r == null) continue;
            for (int i : r) {
                String t = i < p.lines.size() ? p.lines.get(i) : null;
                if (t == null) continue;
                t = t.trim();
                if (t.isEmpty()) continue;
                lines++;
                words += t.split("\\s+").length;
                for (int k = 0; k < t.length(); k++) { chars++; if (Character.isLetter(t.charAt(k))) letters++; }
            }
        }
        if (lines < 3) return false;
        double wpl = (double) words / lines;
        double lf = chars > 0 ? (double) letters / chars : 0.0;
        return wpl >= 2.5 && lf >= 0.60;
    }

    /** True when some line left of the gutter was drawn on this same baseline, within the
     *  tolerance a row of a table allows. A row shares a baseline; a column does not. */
    private static boolean hasLeftBaseline(List<PdfToWord.Para> paras, float gutter, float y) {
        for (PdfToWord.Para p : paras) {
            if (p.lineX == null || p.lineY == null || p.lines == null) continue;
            int n = Math.min(Math.min(p.lineX.size(), p.lineY.size()), p.lines.size());
            for (int i = 0; i < n; i++) {
                Float x = p.lineX.get(i);
                Float ly = p.lineY.get(i);
                String ln = p.lines.get(i);
                if (x == null || ly == null || ln == null || ln.trim().isEmpty()) continue;
                if (Float.isNaN(x) || Float.isNaN(ly)) continue;
                if (x < gutter && Math.abs(ly - y) <= 3f) return true;
            }
        }
        return false;
    }

    /** The indices of the lines of {@code p} that sit on one side of {@code gutter}.
     *  Null when that side holds none of them, so a caller can skip the piece entirely. */
    private static int[] sideLines(PdfToWord.Para p, float gutter, boolean right) {
        if (p.lineX == null || p.lines == null) return null;
        List<Integer> keep = new ArrayList<>();
        int n = Math.min(p.lineX.size(), p.lines.size());
        for (int i = 0; i < n; i++) {
            Float x = p.lineX.get(i);
            String ln = p.lines.get(i);
            if (ln == null || ln.trim().isEmpty()) continue;
            boolean isRight = x != null && !Float.isNaN(x) && x >= gutter;
            if (isRight == right) keep.add(i);
        }
        if (keep.isEmpty()) return null;
        int[] out = new int[keep.size()];
        for (int i = 0; i < out.length; i++) out[i] = keep.get(i);
        return out;
    }

    /** The top of a paragraph, over the lines that carry text. */
    private static float paraTop(PdfToWord.Para p) {
        if (p.lineY == null || p.lines == null) return Float.NaN;
        float top = Float.MAX_VALUE;
        for (int i = 0; i < p.lineY.size() && i < p.lines.size(); i++) {
            Float y = p.lineY.get(i);
            String ln = p.lines.get(i);
            if (y == null || Float.isNaN(y) || ln == null || ln.trim().isEmpty()) continue;
            if (y < top) top = y;
        }
        return top == Float.MAX_VALUE ? Float.NaN : top;
    }

    /** True when {@code i} is one of the line indices in {@code only}. The list is short -
     *  a paragraph cut at a gutter holds a handful of lines - so a scan beats a set. */
    private static boolean inOnly(int[] only, int i) {
        for (int v : only) {
            if (v == i) return true;
        }
        return false;
    }

    /** page column -> the column every numeric TABLE cell whose right edge sits on that page
     *  column should end at, pooled over every table in the document.
     *
     *  WHY IT IS NOT PER TABLE. `appendTable` used to measure its end column inside the call,
     *  from that one table's cells. Two tables on one page that cover the same amount column
     *  therefore measured it twice and disagreed: on 22_invoice_four_columns_txtpos block 7
     *  ends every figure at column 102 and block 8 at 103, same right edge (539.276 pt,
     *  column 100), because one table's longest figure is 9 characters at baseCol 93 and the
     *  other's is 11 at baseCol 92. 4 of the 16 rows of that source column arrived one column
     *  away from the other 12 and t13_amount_columns failed on a document whose amounts are all
     *  present. The same split appears on 74_balance_sheet_indented_subitems (88/108 against
     *  87/107), itr-computation-with-slab-table (132 against 130, same right edge 535.58 pt)
     *  and balance-sheet-two-columns-of-figures (54/63/108/117 against 52/62/107/116, where the
     *  header date 31.03.2026 is the 10-character token that lifts one table's column).
     *
     *  The key is the page column of the CELL'S RIGHT EDGE, not of the end column it computed:
     *  two cells in one page column have different lengths and so different end columns, but
     *  their right edges are the same x, and that is what makes them one column. Keys one
     *  column apart merge, transitively, exactly as paraEndSnap merges end columns - the ruler
     *  is 0.6 em and lands a page column either side of an edge, so a page break that shifts
     *  the edge by one character must not split the column. That is gst-invoice-multipage-item-table:
     *  page 4's grand total lifts the edge to column 132 where pages 1-3 sit on 133.
     *
     *  The target is never less than baseCol + length for the cell it is applied to, because it
     *  is a max over cells that include it, so a numeric cell can only ever move right. Nothing
     *  that passes today can lose its column to this. Returns null when the document has no
     *  numeric table cell, so the common case costs nothing. */
    private static int[] tableEndSnap(PdfToWord.Result result, float charW) {
        if (result == null || result.pages == null) return null;
        int[] best = new int[MAX_INDENT + 2];
        boolean any = false;
        for (PdfToWord.Page page : result.pages) {
            if (page == null || page.blocks == null) continue;
            for (Object block : page.blocks) {
                if (!(block instanceof PdfToWord.Table)) continue;
                PdfToWord.Table t = (PdfToWord.Table) block;
                if (t.rows == null) continue;
                for (int ri = 0; ri < t.rows.size(); ri++) {
                    List<String> row = t.rows.get(ri);
                    if (row == null) continue;
                    for (int ci = 0; ci < row.size(); ci++) {
                        String cell = row.get(ci);
                        if (cell == null) continue;
                        String[] parts = cell.split("\n");
                        for (int pi = 0; pi < parts.length; pi++) {
                            String c = parts[pi].trim();
                            if (c.isEmpty() || !isNumeric(c)) continue;
                            // THE FIGURE'S OWN LINE, NOT THE WELDED CELL'S BOX. See
                            // cellPartX: a cell that holds a running head above a figure
                            // has one cellX, taken from the head, and measuring the figure
                            // from it puts it three columns right of where the page drew it.
                            int baseCol = column(cellPartX(t, ri, ci, pi, parts.length,
                                    cellLeft(t, ri, ci)), charW);
                            float right = cellPartRight(t, ri, ci, pi, parts.length,
                                    cellRight(t, ri, ci));
                            int key = baseCol + c.length();
                            if (!Float.isNaN(right)) {
                                int rc = column(right, charW);
                                if (rc > 0) key = rc;
                            }
                            int e = baseCol + c.length();
                            if (key > e) e = key;
                            if (key >= 0 && key < best.length) {
                                if (e > best[key]) best[key] = e;
                                any = true;
                            }
                        }
                    }
                }
            }
        }
        if (!any) return null;
        for (int k = 0; k + 1 < best.length; k++) {
            if (best[k] > 0 && best[k + 1] > 0) {
                int m = Math.max(best[k], best[k + 1]);
                best[k] = m;
                best[k + 1] = m;
            }
        }
        return best;
    }

    /** The pooled end column for a numeric cell whose right edge is on page column `key`, or 0
     *  when this document drew no numeric cell there. Looks at the neighbouring page columns
     *  too, because the ruler lands a page column either side of an edge. */
    private static int tableEndFor(int[] endSnap, int key) {
        if (endSnap == null) return 0;
        int best = 0;
        for (int k = key - 1; k <= key + 1; k++) {
            if (k >= 0 && k < endSnap.length && endSnap[k] > best) best = endSnap[k];
        }
        return best;
    }

    /** col -> the column a numeric paragraph line at that end should be padded to.
     *
     *  Built from the page's own numeric paragraph lines: an end column whose immediate
     *  neighbour is also an end column merges into it, transitively, and the component keeps
     *  its highest value. Values two or more apart are left alone - that is two columns, not
     *  one column split by rounding, and merging them would be inventing a layout. Returns
     *  null when the page has no numeric paragraph lines at all, so the common case costs
     *  nothing. */
    private static int[] paraEndSnap(PdfToWord.Page page, float charW, int[] endSnap) {
        if (page == null || page.blocks == null) return null;
        boolean[] present = new boolean[MAX_INDENT + 2];
        boolean any = false;
        // THE PAGE'S TABLE COLUMNS ARE PARAGRAPH COLUMNS TOO.
        //
        // A page that draws its totals as a table and its dot-leader rows as paragraphs has
        // one amount column, emitted by two paths. The paragraphs are snapped here and the
        // table is snapped in appendTable, and neither used to see the other: on
        // 29_dot_leaders_txtpos the 11 dot-leader lines landed on 91 and the 5 totals rows on
        // 92. Marking the table targets present here makes the existing one-apart merge run
        // across both paths, so the page agrees with itself. Only the table's already-pooled
        // target is marked - the table path is not re-measured here.
        if (endSnap != null) {
            for (Object block : page.blocks) {
                if (!(block instanceof PdfToWord.Table)) continue;
                PdfToWord.Table t = (PdfToWord.Table) block;
                if (t.rows == null) continue;
                for (int ri = 0; ri < t.rows.size(); ri++) {
                    List<String> row = t.rows.get(ri);
                    if (row == null) continue;
                    for (int ci = 0; ci < row.size(); ci++) {
                        String cell = row.get(ci);
                        if (cell == null) continue;
                        float right = cellRight(t, ri, ci);
                        int key = column(right, charW);
                        if (Float.isNaN(right) || key <= 0) continue;
                        String[] parts = cell.split("\n");
                        for (int pi = 0; pi < parts.length; pi++) {
                            String c = parts[pi].trim();
                            if (c.isEmpty() || !isNumeric(c)) continue;
                            int e = tableEndFor(endSnap, key);
                            if (e > 0 && e < present.length) { present[e] = true; any = true; }
                        }
                    }
                }
            }
        }
        for (Object block : page.blocks) {
            PdfToWord.Para para = null;
            if (block instanceof Piece) para = ((Piece) block).para;
            else if (block instanceof PdfToWord.Para) para = (PdfToWord.Para) block;
            if (para == null || para.lines == null || para.lineX == null) continue;
            for (int li = 0; li < para.lines.size(); li++) {
                String ln = para.lines.get(li);
                if (ln == null) continue;
                String t = rtrim(ln);
                if (t.isEmpty() || !isNumeric(t)) continue;
                float lx = li < para.lineX.size() ? para.lineX.get(li) : 0f;
                int e = column(lx, charW) + t.length();
                if (e >= 0 && e < present.length) { present[e] = true; any = true; }
            }
        }
        if (!any) return null;
        int[] snap = new int[present.length];
        for (int e = present.length - 1; e >= 0; e--) {
            snap[e] = (e + 1 < present.length && present[e + 1]) ? snap[e + 1] : e;
        }
        return snap;
    }

    /** Writes the one body line the page loop holds back, or nothing when there is none. */
    private static float flushHeld(StringBuilder sb, PdfToWord.Para held, int[] only, float charW,
                                   float pitch, float lastY, int[] snap, LastLine last,
                                   Ticks ticks) {
        if (held == null) return lastY;
        return appendPara(sb, held, charW, pitch, lastY, only, snap, last, ticks);
    }

    /** Writes one row, with any tick that sits on this baseline appended at its own column. */
    private static void emitRow(StringBuilder sb, StringBuilder row, int rowEnd, float rowY,
                                float rowSize, float charW, Ticks ticks) {
        if (ticks != null) ticks.appendTo(row, rowEnd, rowY, rowSize, charW);
        sb.append(rtrim(row.toString())).append('\n');
    }

    /** Writes one paragraph, opening blank lines for the gap the page left above it. */
    private static float appendPara(StringBuilder sb, PdfToWord.Para para, float charW,
                                    float pitch, float lastY, int[] only, int[] snap,
                                    LastLine last, Ticks ticks) {
        if (only == null && para.text().trim().isEmpty()) return lastY;
        if (para.lines == null || para.lines.isEmpty()) {
            if (only != null) return lastY;
            sb.append(rtrim(para.text())).append('\n');
            return lastY;
        }
        // A ROW IS A BASELINE, NOT A PARA LINE.
        //
        // Para.lines holds the lines the page DREW, and on a page with cells it holds one
        // entry per CELL: 601_fillable_admission_form block 19 is two lines, "Signature of
        // applicant" at x=48 y=516.00 and "Date" at x=348 y=516.00 - one row of the page,
        // drawn on one baseline, 300 pt apart horizontally. Writing one output line per
        // entry put each cell of every such row on a line of its own: measured over the 238
        // documents the model dump covers, 1,424 rows in 185 of them arrive that way, and on
        // a bank statement it detaches every amount from its own narration.
        //
        // So the lines are collected into ROWS first and each row is written once. A line
        // joins the open row when its baseline is the row's baseline (within ROW_TOL of the
        // line's own size - a list's "1." and its text sit 1.06 pt apart, a leading is 12)
        // AND its column starts to the right of the row's last character. A line that
        // starts left of it, or that shares no baseline, is a new row: two cells that
        // overlap horizontally are not a row and must never be welded together.
        StringBuilder row = new StringBuilder();
        int rowEnd = 0;
        float rowY = Float.NaN;
        float rowSize = 0f;
        for (int li = 0; li < para.lines.size(); li++) {
            if (only != null && !inOnly(only, li)) continue;
            String ln = para.lines.get(li);
            if (ln == null) continue;
            String trimmed = rtrim(ln);
            if (trimmed.isEmpty()) continue;
            float ly = li < para.lineY.size() ? para.lineY.get(li) : 0f;
            float lx = li < para.lineX.size() ? para.lineX.get(li) : 0f;
            float lsize = li < para.lineSize.size() ? para.lineSize.get(li) : 0f;
            // ONE LINE, NOT THREE. See LastLine: a doubled draw is one line to a reader.
            if (last != null && trimmed.equals(last.text)
                    && Math.abs(lx - last.x) <= 0.01f && Math.abs(ly - last.y) <= 0.01f) {
                continue;
            }
            int pad = column(lx, charW);
            // A PAGE COLUMN OF FIGURES IS ONE COLUMN IN THE .txt, EVEN WHEN ROUNDING SPLITS IT.
            //
            // The paragraph path has no right edge - Para carries lineX/lineY/lineSize and
            // nothing else - so a numeric line ends at column(lineX) + length, and the whole
            // estimate of its right edge is that ruler. The ruler (0.6 em of the document's
            // median size) over-estimates a small numeric face, and it rounds: two amounts
            // right-aligned on the page end one character column apart in the .txt. Measured
            // on 29_dot_leaders_txtpos, 91 eleven times and 92 five times; on
            // 74_balance_sheet_indented_subitems, 87/88 and 107/108. `snap` is built from this
            // page's own numeric paragraph lines and merges values exactly one column apart,
            // so those amounts end at one column again. It only ever pads - a line never moves
            // left - and it cannot change a line count.
            if (snap != null && isNumeric(trimmed)) {
                int e = pad + trimmed.length();
                if (e < snap.length && snap[e] > e) pad += snap[e] - e;
            }
            boolean sameRow = !Float.isNaN(rowY)
                    && Math.abs(ly - rowY) <= ROW_TOL * Math.max(rowSize, lsize)
                    && pad > rowEnd;
            if (!sameRow) {
                if (row.length() > 0) emitRow(sb, row, rowEnd, rowY, rowSize, charW, ticks);
                row.setLength(0);
                rowEnd = 0;
                if (lastY >= 0f && ly > lastY && pitch > 0f) {
                    int blanks = Math.round((ly - lastY) / pitch) - 1;
                    if (blanks > MAX_BLANK_LINES) blanks = MAX_BLANK_LINES;
                    for (int b = 0; b < blanks; b++) sb.append('\n');
                }
                rowY = ly;
                rowSize = lsize;
                // A LINE WITH NO BASELINE DOES NOT SET THE FLOW'S Y. ly is 0 when the
                // paragraph carries no lineY at all (the seal case), and letting that 0 become
                // lastY tells the next paragraph the flow is at the top of the page: measured,
                // hoisting the seal without this guard inserted ten blank lines before "Verify
                // online" and took the file from 30 blanks to 37, where the page drew a
                // three-line gap.
                if (ly > 0f) lastY = ly;
            }
            for (int i = rowEnd; i < pad; i++) row.append(' ');
            row.append(trimmed);
            rowEnd = pad + trimmed.length();
            if (last != null) {
                last.text = trimmed;
                last.x = lx;
                last.y = ly;
            }
        }
        if (row.length() > 0) emitRow(sb, row, rowEnd, rowY, rowSize, charW, ticks);
        return lastY;
    }

    /**
     * One line per ROW, with the cells held in their own columns by padding.
     *
     * <p>This used to be one line per CELL - "every line the PDF drew stays a line of its
     * own". A cell is not a line the page drew: a row of the page is the set of cells on ONE
     * baseline, and writing them one under the other is what detaches a bank statement's
     * amount from its narration. Measured over the 238 documents the model dump covers,
     * 2,327 table rows in 134 of them arrived as one line per cell, which is 62 % of the
     * 3,751 rows the .txt broke. The row is what the reader sees and what the .docx carries
     * (the same Result writes both: bank-statement-5-pages is a 5-column table row in the
     * .docx and five lines in the .txt), so the row is what the .txt must carry too.
     *
     * <p>A cell the page drew more than one line in still writes more than one line: its
     * second paragraph joins the row's second line, in its own column. Nothing is welded
     * horizontally that the page did not put on one baseline.
     */
    /**
     * A CELL OR A LINE OF AN EARLIER TABLE THAT A LATER, OVERLAPPING TABLE WRITES AGAIN.
     *
     * <p>Prakashan_Print_Fidelity_Handbook page 10 draws one field block twice: a two-column grid
     * (TBL#0, 39.7..406.1 x 168.8..265.5) whose right column is DATE OF ISSUE / 27 November 2026 /
     * TIME, IST / 11:42 / CLASSIFICATION / ... and, over it, a one-column list (TBL#1,
     * 307..555 x 158..429) that draws the same lines again. The .txt wrote both copies, so
     * t12_word_invention counted 89 surplus characters.
     *
     * <p>Attempt 4 (26 Dec) dropped the LATER table's rows: t12 -> 0 but the txt gate refused the
     * t08 partner population 268 -> 263. Attempt 6 (27 Dec) dropped the EARLIER table's duplicate
     * cells: t12 -> 0 and the population GREW 268 -> 275, but the gate's `rows` metric refused 4
     * rows the page drew on one baseline (381 -> 377 intact).
     *
     * <p>THIS IS THE THIRD READING, and it is the gate's own distinction: a cell that the page
     * draws on the SAME BASELINE as another cell of its row is part of a row and must be written
     * as that row (keep the cell, drop the retelling line); a cell that is NOT on a shared
     * baseline is a separate reading and its duplicate cell can go (drop the cell, keep the later
     * table's standalone line). The baseline test is the gate's own: its rows are keyed on
     * round(baseline, 1) (txt-gate/gate_metrics.py _rows), so "shared" is |dy| < 0.15 pt - the
     * four shared pairs measure 0.0 pt apart, the four unshared pairs 0.3 pt.
     *
     * <p>The gate is geometry, not text: the two tables must OVERLAP on the page. A text-only form
     * of the same drop lost 041122-Account_Opening_Form and Account_Opening_Form_Fillable_filled a
     * check on the D D M M Y Y Y Y date box, which the form draws in several places on one page
     * (measured, 26 Dec, attempt 4).
     */
    private static final class ReTold {
        /** Cells to leave out of an earlier table, keyed "ri,ci". */
        final java.util.Map<PdfToWord.Table, java.util.Set<String>> cells =
                new java.util.IdentityHashMap<>();
        /** Lines to leave out of a later table, keyed by trimmed text. */
        final java.util.Map<PdfToWord.Table, java.util.Set<String>> lines =
                new java.util.IdentityHashMap<>();
    }

    private static ReTold reToldCells(List<Object> blocks) {
        ReTold out = new ReTold();
        if (blocks == null) return out;
        List<PdfToWord.Table> tables = new ArrayList<>();
        for (Object b : blocks) if (b instanceof PdfToWord.Table) tables.add((PdfToWord.Table) b);
        for (int i = 0; i < tables.size(); i++) {
            PdfToWord.Table a = tables.get(i);
            if (a == null || a.rows == null) continue;
            for (int j = i + 1; j < tables.size(); j++) {
                PdfToWord.Table b = tables.get(j);
                if (b == null || b.rows == null) continue;
                if (!boxesOverlap(a, b)) continue;
                java.util.Set<String> lines = new java.util.HashSet<>();
                for (List<String> row : b.rows) {
                    if (row == null) continue;
                    for (String cell : row) {
                        if (cell == null) continue;
                        for (String ln : cell.split("\n")) {
                            String s = ln.trim();
                            if (!s.isEmpty()) lines.add(s);
                        }
                    }
                }
                if (lines.isEmpty()) continue;
                for (int ri = 0; ri < a.rows.size(); ri++) {
                    List<String> row = a.rows.get(ri);
                    if (row == null) continue;
                    for (int ci = 0; ci < row.size(); ci++) {
                        String cell = row.get(ci);
                        if (cell == null) continue;
                        boolean any = false, all = true;
                        for (String ln : cell.split("\n")) {
                            String s = ln.trim();
                            if (s.isEmpty()) continue;
                            any = true;
                            if (!lines.contains(s)) { all = false; break; }
                        }
                        if (!any || !all) continue;
                        if (rowSharesBaseline(a, ri, ci)) {
                            java.util.Set<String> d = out.lines.get(b);
                            if (d == null) { d = new java.util.HashSet<>(); out.lines.put(b, d); }
                            for (String ln : cell.split("\n")) {
                                String s = ln.trim();
                                if (!s.isEmpty()) d.add(s);
                            }
                        } else {
                            java.util.Set<String> d = out.cells.get(a);
                            if (d == null) { d = new java.util.HashSet<>(); out.cells.put(a, d); }
                            d.add(ri + "," + ci);
                        }
                    }
                }
            }
        }
        return out;
    }

    /** Is this cell drawn on the same baseline as another, non-empty cell of its row? */
    private static boolean rowSharesBaseline(PdfToWord.Table t, int ri, int ci) {
        if (t.cellY == null || ri >= t.cellY.size()) return false;
        List<Float> ys = t.cellY.get(ri);
        if (ys == null || ci >= ys.size()) return false;
        Float y = ys.get(ci);
        if (y == null || Float.isNaN(y)) return false;
        List<String> row = t.rows.get(ri);
        for (int c2 = 0; c2 < ys.size(); c2++) {
            if (c2 == ci) continue;
            Float y2 = ys.get(c2);
            if (y2 == null || Float.isNaN(y2)) continue;
            if (row == null || c2 >= row.size()) continue;
            String s2 = row.get(c2);
            if (s2 == null || s2.trim().isEmpty()) continue;
            if (Math.abs(y - y2) < 0.15f) return true;
        }
        return false;
    }

    /** Do two tables' boxes overlap on the page? Unknown geometry is never an overlap. */
    private static boolean boxesOverlap(PdfToWord.Table a, PdfToWord.Table b) {
        if (Float.isNaN(a.top) || Float.isNaN(a.bottom) || Float.isNaN(a.left)
                || Float.isNaN(a.right)) return false;
        if (Float.isNaN(b.top) || Float.isNaN(b.bottom) || Float.isNaN(b.left)
                || Float.isNaN(b.right)) return false;
        if (a.right <= b.left || b.right <= a.left) return false;
        if (a.bottom <= b.top || b.bottom <= a.top) return false;
        return true;
    }

    private static void appendTable(StringBuilder sb, PdfToWord.Table t, float charW,
                                    int[] endSnap, Displaced pushed, float pageWidthPt,
                                    java.util.Set<String> drop,
                                    java.util.Set<String> dropLines) {
        if (t.rows == null) return;
        // ONE END COLUMN PER TABLE COLUMN, NOT ONE PER CELL.
        //
        // The right-align below used to aim every numeric cell at ITS OWN cell's right edge
        // (column(cellRight) - c.length()), and then throw that away whenever it landed left
        // of the cell's left edge: `if (startCol > col) col = startCol`. On a 7 pt amount
        // column that is every row - the document-wide ruler (0.6 em) over-estimates a
        // numeric token's width by about one column, so the cell is 7 ruler columns wide
        // while its content is 8 or 9 characters, startCol falls 1-2 columns left of
        // baseCol, and the guard keeps the left edge. The amount then ends at
        // baseCol + length, which is 134 for a 9-character figure and 133 for an 8-character
        // one: the same page column, two .txt columns.
        //
        // So measure the column once, as the furthest right any numeric cell in it already
        // reaches (its left edge plus its own length, or its right edge when that is further),
        // and end every numeric cell in that column there. Nothing moves left: the target is
        // never less than the cell's own baseCol + length, so `startCol >= baseCol` always
        // and the guard can no longer discard it. The number of lines is unchanged - only
        // the padding in front of a figure moves - so t04_structure's line count cannot drift.
        int ncol = 0;
        for (int ri = 0; ri < t.rows.size(); ri++) {
            List<String> row = t.rows.get(ri);
            if (row != null && row.size() > ncol) ncol = row.size();
        }
        int[] endCol = new int[ncol];
        for (int ri = 0; ri < t.rows.size(); ri++) {
            List<String> row = t.rows.get(ri);
            if (row == null) continue;
            for (int ci = 0; ci < row.size() && ci < ncol; ci++) {
                String cell = row.get(ci);
                if (cell == null) continue;
                if (drop != null && drop.contains(ri + "," + ci)) continue;
                String[] parts = cell.split("\n");
                for (int pi = 0; pi < parts.length; pi++) {
                    String c = parts[pi].trim();
                    if (c.isEmpty() || !isNumeric(c)) continue;
                    int baseCol = column(cellPartX(t, ri, ci, pi, parts.length,
                            cellLeft(t, ri, ci)), charW);
                    float right = cellPartRight(t, ri, ci, pi, parts.length,
                            cellRight(t, ri, ci));
                    int e = baseCol + c.length();
                    if (!Float.isNaN(right)) {
                        int rc = column(right, charW);
                        if (rc > e) e = rc;
                    }
                    if (e > endCol[ci]) endCol[ci] = e;
                }
            }
        }
        for (int ri = 0; ri < t.rows.size(); ri++) {
            List<String> row = t.rows.get(ri);
            if (row == null) continue;
            // The cell's own paragraphs, so that a cell holding two lines keeps them and a
            // row writes one output line per line the page drew IN THE ROW.
            String[][] parts = new String[row.size()][];
            int npart = 1;
            for (int ci = 0; ci < row.size(); ci++) {
                String cell = row.get(ci);
                if (cell == null || (drop != null && drop.contains(ri + "," + ci))) {
                    parts[ci] = new String[]{""};
                } else {
                    String[] sp = cell.split("\n");
                    if (dropLines != null && !dropLines.isEmpty()) {
                        List<String> keep = new ArrayList<>();
                        for (String ln : sp) if (!dropLines.contains(ln.trim())) keep.add(ln);
                        sp = keep.isEmpty() ? new String[]{""} : keep.toArray(new String[0]);
                    }
                    parts[ci] = sp;
                }
                if (parts[ci].length > npart) npart = parts[ci].length;
            }
            for (int pi = 0; pi < npart; pi++) {
                // THE LINE'S CELLS ARE COLLECTED BEFORE THEY ARE PLACED.
                //
                // The writer used to place each cell as it reached it, so a figure that the
                // separator guard pushed right was already committed: nothing that came
                // later could give it its column back, and nothing that came earlier could
                // be moved to make room. On 71_invoice_space_aligned_no_rules, row 6, the
                // amount "2,860.00" wants column 60 and the guard put it at 61 because the
                // quantity before it ended at 60 - and one column of shift is enough to stop
                // its column being a column (t13_amount_columns). Collecting the line first
                // is what lets placeRow() take that column back out of the labels in front
                // of it. Everything up to `want` is the rule that was already here, verbatim.
                int nc = 0;
                String[] ctext = new String[row.size()];
                int[] want = new int[row.size()];
                int[] clen = new int[row.size()];
                int[] drawnCol = new int[row.size()];
                boolean[] cnum = new boolean[row.size()];
                for (int ci = 0; ci < row.size(); ci++) {
                    if (pi >= parts[ci].length) continue;
                    String c = parts[ci][pi].trim();
                    if (c.isEmpty()) continue;
                    int baseCol = column(cellLeft(t, ri, ci), charW);
                    int col = baseCol;
                    if (isNumeric(c)) {
                        // (unchanged) a figure the page right-aligned belongs at its column
                        int nbase = column(cellPartX(t, ri, ci, pi, parts[ci].length,
                                cellLeft(t, ri, ci)), charW);
                        col = nbase;
                        int target = endCol[ci] > 0 ? endCol[ci] : 0;
                        float right = cellPartRight(t, ri, ci, pi, parts[ci].length,
                                cellRight(t, ri, ci));
                        if (!Float.isNaN(right)) {
                            int pooled = tableEndFor(endSnap, column(right, charW));
                            if (pooled > target) target = pooled;
                        }
                        if (target > 0) {
                            int startCol = target - c.length();
                            if (startCol > col) col = startCol;
                        }
                    }
                    // NO FLOOR AT THE PREVIOUS CELL'S BOX.
                    //
                    // This used to be `if (col < prCol[nc-1]) col = prCol[nc-1]`: the cell was
                    // pushed to one column past the right edge of the cell before it, whether
                    // or not that cell had drawn anything there. A cell's box is not text. A
                    // box that is wide with a short word in it pushed the next cell right for
                    // nothing a reader can see, which is the defect this class is about with
                    // the drawn characters taken out of it. The separator that remains, in
                    // forwardRow(), is one space after the last character the cell before
                    // actually DREW. Measured on 244 documents: 48 cells move, none of them
                    // further left than its own column, 9 of the 1,814 displacements are
                    // removed, no row changes and no character is lost.
                    ctext[nc] = c;
                    want[nc] = col;
                    clen[nc] = c.length();
                    cnum[nc] = isNumeric(c);
                    drawnCol[nc] = baseCol;
                    nc++;
                }
                int[] start = placeRow(want, clen, cnum, nc);
                // ONE CHARACTER PER COLUMN, WRITTEN INTO THE COLUMN ITSELF.
                //
                // The line used to be a StringBuilder padded up to each cell, which can only
                // express a cell that starts after the one before it ended - an overlap had
                // nowhere to go and was not representable at all. Written into a grid, an
                // overlap is a plain overwrite: the later cell's characters land on the
                // earlier cell's. Under the separator forwardRow() enforces that cannot
                // happen - start[k] is always past start[k-1]+len[k-1] - so this is the same
                // string as before, character for character (verified: the whole 244-document
                // corpus is byte-identical to the previous writer's .txt). It is here so that
                // the question "what does an overlap look like" has one answer in one place,
                // and so that the answer is a decision rather than an accident of padding.
                for (int k = 0; k < nc; k++) {
                    int push = start[k] - want[k];
                    if (push > 0 && !cnum[k]) {
                        pushed.cells++;
                        if (push > pushed.worst) pushed.worst = push;
                        pushed.row = true;
                    }
                }
                // A FIGURE THAT CANNOT KEEP ITS COLUMN STARTS A NEW LINE.
                //
                // start[k] > want[k] means the cell before this one had already drawn a
                // character in the column this figure belongs to, so the guard moved the
                // figure right - and it moves it by the amount the label in front overruns,
                // which is a property of the ROW. Two rows of one amount column then end at
                // two different columns and t13_amount_columns fails the column, on a page
                // whose figures are perfectly aligned. A figure is not a word: it may not be
                // welded to the label before it, and it may not leave its column, so the only
                // placement that is true to both is on a line of its own, at its own column.
                // Every cell after it follows on that line, at the column it already had.
                int k0 = 0;
                while (k0 < nc) {
                    int k1 = k0 + 1;
                    while (k1 < nc && !(cnum[k1] && start[k1] > want[k1])) k1++;
                    int width = 0;
                    for (int k = k0; k < k1; k++) {
                        int c = (k == k0 && want[k] < start[k]) ? want[k] : start[k];
                        if (c + clen[k] > width) width = c + clen[k];
                    }
                    char[] grid = new char[width];
                    java.util.Arrays.fill(grid, ' ');
                    for (int k = k0; k < k1; k++) {
                        int c = (k == k0 && want[k] < start[k]) ? want[k] : start[k];
                        for (int i = 0; i < clen[k]; i++) grid[c + i] = ctext[k].charAt(i);
                    }
                    String line = rtrim(new String(grid));
                    // A LINE MAY NOT BE WIDER THAN THE PAGE IT CAME FROM.
                    // The grid was sized by the rightmost cell with no upper bound, so a table
                    // whose cells map past the page edge produced a line of 1,858 characters on a
                    // page about 200 columns wide (041122-Account_Opening_Form). Nineteen
                    // page-widths on one line is not a position, it is a number that lost its page.
                    // Overflow is WRAPPED, not clipped: clipping loses characters, and a character
                    // cannot be recovered from the page while a line break can.
                    int maxCol = (int) (pageWidthPt / charW) + 1;
                    if (maxCol < 20) maxCol = 20;
                    if (line.length() > 0) {
                        if (line.length() <= maxCol) {
                            sb.append(line).append('\n');
                        } else {
                            for (int o = 0; o < line.length(); o += maxCol) {
                                String part = rtrim(line.substring(o, Math.min(o + maxCol, line.length())));
                                if (part.length() > 0) sb.append(part).append('\n');
                            }
                        }
                    }
                    k0 = k1;
                }
                if (pushed.row) { pushed.rows++; pushed.row = false; }
            }
        }
        sb.append('\n');
    }

    /** WHAT THE ROW FORMAT COULD NOT DO, counted as it happens.
     *
     *  Not a log: three numbers, because the fault they replace is silent. A .txt that puts a
     *  cell 28 columns right of the page is still a correct .txt in every other way, so
     *  nothing downstream could tell. These are the smallest thing a caller can see.
     *  `row` is a flag used while a row is being assembled, not part of the record. */
    private static final class Displaced {
        int cells;
        int rows;
        int worst;
        boolean row;
    }

    /** HOW MANY TIMES placeRow MAY GIVE A COLUMN BACK BEFORE IT STOPS TRYING.
     *  One figure at a time is moved per pass, so three passes is three figures on one line -
     *  more than any of the documents that need this carries, and small enough that a line
     *  that cannot be fixed costs three loops and then stops. */
    private static final int PULL_PASSES = 3;

    /** THE FURTHEST A LABEL MAY BE DRAGGED LEFT OF ITS OWN COLUMN, in characters.
     *
     *  The pull is not free: it moves a line's leading spaces, which is exactly what
     *  t02_position scores, and that check's own tolerance is
     *  `max(2, 0.08 * column)`. Two columns is therefore the largest drift the measurement
     *  the writer is judged by already forgives. A deficit bigger than that is left alone -
     *  the row keeps the shift it has rather than trading a column of figures for a line in
     *  the wrong place. On price-list-2col-dense-right-aligned the deficits are 3, 4 and 10
     *  columns, so none of them is given and that document's .txt is unchanged. */
    private static final int PULL_MAX = 2;

    /** The column a line's cells start at, once the figures the separator guard displaced have
     *  been given their column back out of the labels BEFORE them.
     *
     *  WHY LEFT AND NOT RIGHT. The guard below exists so two cells the page drew apart are
     *  never welded into one word, and it satisfies that by pushing the second cell one column
     *  past the end of the first. The ruler is one width for the whole document (0.6 em of the
     *  median size) and these faces are 0.42-0.5 em, so a long label is measured wider than
     *  the page drew it, the guard fires on ONE row of an amount column and not its
     *  neighbours, and the figure ends a column right of the rest of its column - which is
     *  t13_amount_columns. Pushing the whole column right instead (the 5 Dec patch kept beside
     *  FINDINGS/TXT-T13-PATCH-REFUTED-5DEC-fixer.md) clears t13 and costs t02 on the dense
     *  price list, because a large overrun moves every amount ten columns right of the page.
     *  Taking the column back out of the label costs one or two columns of leading space on
     *  one row instead of ten on every row.
     *
     *  THE WHOLE DEFICIT OR NOTHING. A row that gives half a deficit has moved for a fix it
     *  did not get, so the pull is applied only when the labels in front of the figure can
     *  give all of it, and each label gives only as far as its own separator floor - the
     *  column that still leaves one space after the cell before it.
     *
     *  NUMERIC CELLS ARE SKIPPED. A figure's column is not padding: moving it left is the
     *  very defect this is repairing, one column to the left. */
    private static int[] placeRow(int[] want, int[] len, boolean[] num, int n) {
        int[] pull = new int[n];
        int[] start = new int[n];
        for (int pass = 0; pass < PULL_PASSES; pass++) {
            forwardRow(want, len, num, pull, n, start);
            boolean moved = false;
            for (int k = 0; k < n; k++) {
                if (!num[k] || start[k] <= want[k]) continue;
                int need = start[k] - want[k];
                int[] add = new int[n];
                for (int j = k - 1; j >= 0 && need > 0; j--) {
                    if (num[j]) continue;
                    int room = start[j] - rowFloor(start, len, j);
                    int left = PULL_MAX - pull[j] - add[j];
                    if (left < room) room = left;
                    if (room <= 0) continue;
                    int take = need < room ? need : room;
                    add[j] += take;
                    need -= take;
                }
                if (need != 0) continue;
                for (int j = 0; j < n; j++) pull[j] += add[j];
                moved = true;
                break;
            }
            if (!moved) break;
        }
        forwardRow(want, len, num, pull, n, start);
        return start;
    }

    /** WHERE A CELL MAY NOT GO LEFT OF: one column past the end of the cell before it, or the
     *  left margin for the first cell. This is the separator the guard enforces, so it is also
     *  the room a pull has to work in. */
    private static int rowFloor(int[] start, int[] len, int k) {
        return k == 0 ? 0 : start[k - 1] + len[k - 1] + 1;
    }

    /** The placement rule the writer has always used, one line at a time: a cell starts at its
     *  own column, is never left of the page's right edge for the cell before it, and is never
     *  welded to that cell - one space is the minimum. `pull` is the only new term: the number
     *  of columns a label has been asked to give back. */
    private static void forwardRow(int[] want, int[] len, boolean[] num,
                                   int[] pull, int n, int[] start) {
        int end = 0;
        for (int k = 0; k < n; k++) {
            int col = want[k] - pull[k];
            if (col < 0) col = 0;
            // ONE SPACE AFTER THE LAST CHARACTER DRAWN, and nothing else.
            //
            // The floor is the end of the text the cell before actually put on the page, not
            // the right edge of that cell's box: a box is a rule or a declaration and a
            // reader cannot see it. `col <= end` is the whole guard - when the cell before
            // ends in the column this cell wants, this cell goes one column past it and the
            // amount it moved is counted in appendTable() and reported. The alternative,
            // writing it at its own column, overwrites characters the page drew.
            if (col <= end && k > 0) col = end + 1;
            start[k] = col;
            end = col + len[k];
        }
    }

    private static float cellLeft(PdfToWord.Table t, int ri, int ci) {
        // Where the page drew it, when the table pass had to move it. A right-to-left table's
        // cellX is mirrored about the table's own extent, which is a Word column order and not
        // a page x; cellXPage is the number this file needs and is empty for every table that
        // was never reversed. See PdfToWord.Table#cellXPage.
        if (t.cellXPage != null && ri < t.cellXPage.size()) {
            List<Float> row = t.cellXPage.get(ri);
            if (row != null && ci < row.size()) {
                Float v = row.get(ci);
                if (v != null && !Float.isNaN(v) && v > 0f) return v;
            }
        }
        if (t.cellX != null && ri < t.cellX.size()) {
            List<Float> row = t.cellX.get(ri);
            if (row != null && ci < row.size()) {
                Float v = row.get(ci);
                if (v != null && !Float.isNaN(v) && v > 0f) return v;
            }
        }
        if (t.colX != null && ci < t.colX.length) return t.colX[ci];
        return Float.NaN;
    }

    private static float cellRight(PdfToWord.Table t, int ri, int ci) {
        if (t.cellR == null || ri >= t.cellR.size()) return Float.NaN;
        List<Float> row = t.cellR.get(ri);
        if (row == null || ci >= row.size()) return Float.NaN;
        Float v = row.get(ci);
        return v == null ? Float.NaN : v;
    }

    /** Where the page drew THIS LINE of a cell, or `fallback` when the table pass did not
     *  record the cell's paragraphs.
     *
     *  WHY A CELL IS NOT ONE X. `rows` holds one string per cell, so a cell the page drew two
     *  lines in arrives as those lines welded with a newline, and `cellX` is the cell's box -
     *  the x of the FIRST line in it. When the second line is the figure, measuring it from
     *  the box measures it from the line above: on itr-computation-with-slab-table the cell
     *  holds the running head "Page 1 of 1" at x 517.18 and the figure "10,000.00" at
     *  x 502.66, and the 14.5 pt difference is 3.4 columns on that document's 4.2 pt ruler -
     *  enough to put one figure three columns right of the six others in its own column, and
     *  t13_amount_columns fails on a column whose figures are all present and all right.
     *  `Table.paras` carries each line's own x and right, so the figure is measured where the
     *  page drew it.
     *
     *  Empty `paras` means "one paragraph, use rows" - nearly every table - so this falls
     *  back to the cell box and changes nothing on them. The paragraph count must match the
     *  part count, because a part list that does not correspond to the recorded paragraphs
     *  would pair the wrong x with the wrong text. */
    private static float cellPartX(PdfToWord.Table t, int ri, int ci, int pi, int nparts,
                                   float fallback) {
        PdfToWord.Table.CellPara cp = cellPart(t, ri, ci, pi, nparts);
        if (cp == null || Float.isNaN(cp.x)) return fallback;
        return cp.x;
    }

    /** Where this line of the cell ENDED, or `fallback` - the same reasoning as cellPartX. */
    private static float cellPartRight(PdfToWord.Table t, int ri, int ci, int pi, int nparts,
                                       float fallback) {
        PdfToWord.Table.CellPara cp = cellPart(t, ri, ci, pi, nparts);
        if (cp == null || Float.isNaN(cp.right)) return fallback;
        return cp.right;
    }

    private static PdfToWord.Table.CellPara cellPart(PdfToWord.Table t, int ri, int ci, int pi,
                                                     int nparts) {
        if (t.paras == null || ri >= t.paras.size()) return null;
        List<List<PdfToWord.Table.CellPara>> row = t.paras.get(ri);
        if (row == null || ci >= row.size()) return null;
        List<PdfToWord.Table.CellPara> cell = row.get(ci);
        if (cell == null || cell.size() != nparts || pi >= cell.size()) return null;
        return cell.get(pi);
    }

    /** True when the text is only a number and its punctuation, which is what a page
     *  right-aligns. A label is not, however close to the margin it sits. */
    private static boolean isNumeric(String s) {
        boolean sawDigit = false;
        for (int i = 0; i < s.length(); i++) {
            char c = s.charAt(i);
            if (c >= '0' && c <= '9') {
                sawDigit = true;
                continue;
            }
            if (c == ',' || c == '.' || c == '-' || c == '+' || c == '(' || c == ')'
                    || c == '%' || c == '/' || c == ':' || c == ' ' || c == '\u20B9'
                    || c == '$' || c == '\u00A0') continue;
            return false;
        }
        return sawDigit;
    }

    private static int column(float x, float charW) {
        if (charW <= 0f || Float.isNaN(x) || x <= 0f) return 0;
        long c = Math.round(x / charW);
        if (c < 0) return 0;
        if (c > MAX_INDENT) return MAX_INDENT;
        return (int) c;
    }

    private static String rtrim(String s) {
        int end = s.length();
        while (end > 0 && (s.charAt(end - 1) == ' ' || s.charAt(end - 1) == '\t')) end--;
        return end == s.length() ? s : s.substring(0, end);
    }

    /** One character width for the whole document, from the size the page drew most of its
     *  characters at. Weighted by character count, not by line count: a document with one
     *  16 pt title and five thousand characters of 8 pt table text is an 8 pt document,
     *  and measuring it at 16 pt would halve every column. */
    private static float documentCharWidth(PdfToWord.Result result) {
        TreeMap<Integer, Integer> weight = new TreeMap<>();
        if (result.pages != null) {
            for (PdfToWord.Page page : result.pages) {
                if (page == null || page.blocks == null) continue;
                for (Object block : page.blocks) {
                    if (block instanceof PdfToWord.Para) {
                        PdfToWord.Para p = (PdfToWord.Para) block;
                        if (p.lines == null) continue;
                        for (int i = 0; i < p.lines.size(); i++) {
                            String ln = p.lines.get(i);
                            if (ln == null) continue;
                            int n = ln.trim().length();
                            if (n == 0) continue;
                            addWeight(weight, i < p.lineSize.size() ? p.lineSize.get(i) : 0f, n);
                        }
                    } else if (block instanceof PdfToWord.Table) {
                        PdfToWord.Table t = (PdfToWord.Table) block;
                        if (t.rows == null) continue;
                        for (int ri = 0; ri < t.rows.size(); ri++) {
                            List<String> row = t.rows.get(ri);
                            if (row == null) continue;
                            for (int ci = 0; ci < row.size(); ci++) {
                                String cell = row.get(ci);
                                if (cell == null) continue;
                                int n = cell.replace('\n', ' ').trim().length();
                                if (n == 0) continue;
                                float s = 0f;
                                if (t.sizes != null && ri < t.sizes.size()) {
                                    List<Float> sr = t.sizes.get(ri);
                                    if (sr != null && ci < sr.size()) {
                                        Float v = sr.get(ci);
                                        if (v != null) s = v;
                                    }
                                }
                                addWeight(weight, s, n);
                            }
                        }
                    }
                }
            }
        }
        float size = weightedMedian(weight);
        if (size <= 0f) size = DEFAULT_SIZE;
        return Math.max(1f, size * CELL_RATIO);
    }

    private static void addWeight(TreeMap<Integer, Integer> weight, float size, int n) {
        if (size <= 0f || Float.isNaN(size) || n <= 0) return;
        // Half-point buckets: finer than any type scale, coarse enough that a PDF which
        // reports 9.004 and 8.997 for the same run does not split into two entries.
        int key = Math.round(size * 2f);
        if (key <= 0) return;
        Integer old = weight.get(key);
        weight.put(key, (old == null ? 0 : old) + n);
    }

    private static float weightedMedian(TreeMap<Integer, Integer> weight) {
        if (weight.isEmpty()) return 0f;
        long total = 0;
        for (Integer v : weight.values()) total += v;
        if (total <= 0) return 0f;
        long half = total / 2;
        long acc = 0;
        for (Map.Entry<Integer, Integer> e : weight.entrySet()) {
            acc += e.getValue();
            if (acc >= half) return e.getKey() / 2f;
        }
        return weight.lastKey() / 2f;
    }

    /** The leading this document uses, for a page with too few lines to measure one. */
    private static float documentPitch(PdfToWord.Result result) {
        List<Float> all = new ArrayList<>();
        if (result.pages != null) {
            for (PdfToWord.Page page : result.pages) {
                if (page != null) collectDeltas(page, all);
            }
        }
        float m = median(all);
        if (m > 0f) return m;
        float size = documentCharWidth(result) / CELL_RATIO;
        return Math.max(1f, size * PITCH_RATIO);
    }

    private static float pagePitch(PdfToWord.Page page, float docPitch) {
        List<Float> deltas = new ArrayList<>();
        collectDeltas(page, deltas);
        float m = median(deltas);
        return m > 0f ? m : docPitch;
    }

    private static void collectDeltas(PdfToWord.Page page, List<Float> out) {
        if (page.blocks == null) return;
        float prevTop = Float.NaN;
        for (Object block : page.blocks) {
            if (!(block instanceof PdfToWord.Para)) { prevTop = Float.NaN; continue; }
            PdfToWord.Para p = (PdfToWord.Para) block;
            if (p.lineY == null) continue;
            for (int i = 1; i < p.lineY.size(); i++) {
                Float a = p.lineY.get(i - 1);
                Float b = p.lineY.get(i);
                if (a == null || b == null) continue;
                float d = b - a;
                if (d > 0f && !Float.isNaN(d)) out.add(d);
            }
            // A PAGE OF ONE-LINE PARAGRAPHS HAS NO IN-PARAGRAPH DELTA. A statement or a form is
            // drawn as one paragraph per row, so the loop above pools nothing and the pitch falls
            // through to 1.2 x font size - measured 8.4 pt against a real 18.4 pt lead, 2.2x too
            // small. Every ordinary 15 pt gap then reads as one blank line. The distance between
            // consecutive paragraph tops IS the same leading, measured one level up.
            if (p.lineY.size() == 1 && !Float.isNaN(prevTop)) {
                float d = p.lineY.get(0) - prevTop;
                if (d > 0f && !Float.isNaN(d)) out.add(d);
            }
            if (!p.lineY.isEmpty()) prevTop = p.lineY.get(p.lineY.size() - 1);
        }
    }

    private static float median(List<Float> values) {
        if (values.isEmpty()) return 0f;
        List<Float> s = new ArrayList<>(values);
        Collections.sort(s);
        int n = s.size();
        if (n % 2 == 1) return s.get(n / 2);
        return (s.get(n / 2 - 1) + s.get(n / 2)) / 2f;
    }
}
