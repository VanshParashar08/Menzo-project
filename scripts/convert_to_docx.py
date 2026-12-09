import re
import os
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

def set_cell_background(cell, hex_color):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:val="clear" w:color="auto" w:fill="{hex_color}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=120, bottom=120, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(f'''
        <w:tcMar {nsdecls("w")}>
            <w:top w:w="{top}" w:type="dxa"/>
            <w:bottom w:w="{bottom}" w:type="dxa"/>
            <w:left w:w="{left}" w:type="dxa"/>
            <w:right w:w="{right}" w:type="dxa"/>
        </w:tcMar>
    ''')
    tcPr.append(tcMar)

def set_table_borders(table, color="D1D5DB", sz="4", val="single"):
    tblPr = table._tbl.tblPr
    borders = parse_xml(f'''
        <w:tblBorders {nsdecls("w")}>
            <w:top w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>
            <w:bottom w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>
            <w:insideH w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>
            <w:left w:val="none"/>
            <w:right w:val="none"/>
            <w:insideV w:val="none"/>
        </w:tblBorders>
    ''')
    tblPr.append(borders)

def add_formatted_runs(paragraph, text, base_font_size=11, is_code=False):
    if is_code:
        run = paragraph.add_run(text)
        run.font.name = "Consolas"
        run.font.size = Pt(base_font_size)
        run.font.color.rgb = RGBColor(0x37, 0x41, 0x51)
        return

    # Replace escaped dollar signs
    text = text.replace(r"\$", "$")
    
    # Tokenize bold and italic
    tokens = re.split(r'(\*\*.*?\*\*|\*.*?\*|`.*?`)', text)
    for token in tokens:
        if not token:
            continue
        if token.startswith("**") and token.endswith("**") and len(token) >= 4:
            run = paragraph.add_run(token[2:-2])
            run.font.name = "Calibri"
            run.font.size = Pt(base_font_size)
            run.bold = True
            run.font.color.rgb = RGBColor(0x11, 0x18, 0x27)
        elif token.startswith("*") and token.endswith("*") and len(token) >= 2:
            run = paragraph.add_run(token[1:-1])
            run.font.name = "Calibri"
            run.font.size = Pt(base_font_size)
            run.italic = True
            run.font.color.rgb = RGBColor(0x37, 0x41, 0x51)
        elif token.startswith("`") and token.endswith("`") and len(token) >= 2:
            run = paragraph.add_run(token[1:-1])
            run.font.name = "Consolas"
            run.font.size = Pt(base_font_size - 1)
            run.font.color.rgb = RGBColor(0xC2, 0x41, 0x0C)
        else:
            run = paragraph.add_run(token)
            run.font.name = "Calibri"
            run.font.size = Pt(base_font_size)
            run.font.color.rgb = RGBColor(0x37, 0x41, 0x51)

def build_docx(md_path, docx_path):
    doc = Document()

    # Set standard margins (1 inch)
    for section in doc.sections:
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(1.0)

        # Header and Footer
        header = section.header
        hp = header.paragraphs[0]
        hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        hrun = hp.add_run("Menzo — Capstone Milestone-1 Proposal")
        hrun.font.name = "Calibri"
        hrun.font.size = Pt(8.5)
        hrun.font.color.rgb = RGBColor(0x9C, 0xA3, 0xAF)

        footer = section.footer
        fp = footer.paragraphs[0]
        fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        frun = fp.add_run("Capstone Project 2026  |  Page Confidential  |  Milestone-1")
        frun.font.name = "Calibri"
        frun.font.size = Pt(8.5)
        frun.font.color.rgb = RGBColor(0x9C, 0xA3, 0xAF)

    with open(md_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    in_code_block = False
    code_block_lines = []
    in_table = False
    table_lines = []

    def flush_table(lines_to_flush):
        if not lines_to_flush:
            return
        parsed_rows = []
        for l in lines_to_flush:
            raw = l.strip()
            if not raw or not raw.startswith('|'):
                continue
            cells = [c.strip() for c in raw.split('|')[1:-1]]
            # Check if separator row
            if all(re.match(r'^:?-+:?$', c) for c in cells):
                continue
            parsed_rows.append(cells)

        if not parsed_rows:
            return

        cols_count = max(len(r) for r in parsed_rows)
        # Normalize cell counts
        for r in parsed_rows:
            while len(r) < cols_count:
                r.append("")

        table = doc.add_table(rows=len(parsed_rows), cols=cols_count)
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        table.autofit = False
        set_table_borders(table, color="D1D5DB")

        # Color scheme - Minimal clean slate
        HEADER_BG = "F3F4F6" # Light neutral slate
        ZEBRA_BG = "FAFAFA"  # Whisper gray

        for row_idx, row_data in enumerate(parsed_rows):
            row = table.rows[row_idx]
            is_header = (row_idx == 0)

            # Prevent row breaking across pages
            trPr = row._tr.get_or_add_trPr()
            trPr.append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))

            if is_header:
                trPr.append(parse_xml(f'<w:tblHeader {nsdecls("w")}/>'))

            for col_idx, cell_value in enumerate(row_data):
                cell = row.cells[col_idx]
                cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
                set_cell_margins(cell, top=130, bottom=130, left=150, right=150)

                if is_header:
                    set_cell_background(cell, HEADER_BG)
                elif row_idx % 2 == 1:
                    set_cell_background(cell, ZEBRA_BG)

                p = cell.paragraphs[0]
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                p.paragraph_format.space_before = Pt(2)
                p.paragraph_format.space_after = Pt(2)
                p.paragraph_format.line_spacing = 1.15

                # Render text
                cell_paragraphs = cell_value.split('<br>')
                for cp_idx, cp_text in enumerate(cell_paragraphs):
                    if cp_idx > 0:
                        p = cell.add_paragraph()
                        p.paragraph_format.space_before = Pt(1)
                        p.paragraph_format.space_after = Pt(1)
                        p.paragraph_format.line_spacing = 1.15

                    if is_header:
                        run = p.add_run(cp_text.replace('**', ''))
                        run.font.name = "Calibri"
                        run.font.size = Pt(9.5)
                        run.bold = True
                        run.font.color.rgb = RGBColor(0x11, 0x18, 0x27)
                    else:
                        add_formatted_runs(p, cp_text, base_font_size=9.5)

        # Space after table
        sp = doc.add_paragraph()
        sp.paragraph_format.space_before = Pt(0)
        sp.paragraph_format.space_after = Pt(6)

    def flush_code_block(lines_to_flush):
        if not lines_to_flush:
            return
        tbl = doc.add_table(rows=1, cols=1)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        cell = tbl.rows[0].cells[0]
        set_cell_background(cell, "F3F4F6")
        set_cell_margins(cell, top=140, bottom=140, left=180, right=180)
        set_table_borders(tbl, color="E5E7EB", sz="8")

        p = cell.paragraphs[0]
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = 1.1

        content = "".join(lines_to_flush)
        add_formatted_runs(p, content, base_font_size=8.5, is_code=True)

        sp = doc.add_paragraph()
        sp.paragraph_format.space_before = Pt(0)
        sp.paragraph_format.space_after = Pt(6)

    i = 0
    while i < len(lines):
        line = lines[i]
        stripped = line.strip()

        # Handle Code blocks
        if stripped.startswith("```"):
            if in_code_block:
                in_code_block = False
                flush_code_block(code_block_lines)
                code_block_lines = []
            else:
                if in_table:
                    in_table = False
                    flush_table(table_lines)
                    table_lines = []
                in_code_block = True
                code_block_lines = []
            i += 1
            continue

        if in_code_block:
            code_block_lines.append(line)
            i += 1
            continue

        # Handle Tables
        if stripped.startswith("|") and stripped.endswith("|"):
            if not in_table:
                in_table = True
                table_lines = []
            table_lines.append(stripped)
            i += 1
            continue
        else:
            if in_table:
                in_table = False
                flush_table(table_lines)
                table_lines = []

        # Horizontal Rule
        if stripped in ["---", "***", "___"]:
            # Horizontal divider line via border/paragraph
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(6)
            p.paragraph_format.space_after = Pt(6)
            p_border = parse_xml(f'<w:pBdr {nsdecls("w")}><w:bottom w:val="single" w:sz="6" w:space="1" w:color="E5E7EB"/></w:pBdr>')
            p._p.get_or_add_pPr().append(p_border)
            i += 1
            continue

        # Blank line
        if not stripped:
            i += 1
            continue

        # Title (# )
        if stripped.startswith("# "):
            title_text = stripped[2:].strip()
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(14)
            p.paragraph_format.space_after = Pt(8)
            run = p.add_run(title_text)
            run.font.name = "Calibri"
            run.font.size = Pt(20)
            run.bold = True
            run.font.color.rgb = RGBColor(0x11, 0x18, 0x27) # Obsidian
            i += 1
            continue

        # Heading 2 (## )
        if stripped.startswith("## "):
            h2_text = stripped[3:].strip()
            # Add page break before every numbered main heading
            if re.match(r'^\d+\.', h2_text):
                doc.add_page_break()
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(14)
            p.paragraph_format.space_after = Pt(4)
            p.paragraph_format.keep_with_next = True
            run = p.add_run(h2_text)
            run.font.name = "Calibri"
            run.font.size = Pt(14)
            run.bold = True
            run.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B) # Deep Slate
            i += 1
            continue

        # Heading 3 (### )
        if stripped.startswith("### "):
            h3_text = stripped[4:].strip()
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(10)
            p.paragraph_format.space_after = Pt(3)
            p.paragraph_format.keep_with_next = True
            run = p.add_run(h3_text)
            run.font.name = "Calibri"
            run.font.size = Pt(12.5)
            run.bold = True
            run.font.color.rgb = RGBColor(0x1F, 0x29, 0x37)
            i += 1
            continue

        # Bullet list item (- or *)
        if re.match(r'^[-*]\s+', stripped):
            item_text = re.sub(r'^[-*]\s+', '', stripped)
            p = doc.add_paragraph(style='List Bullet')
            p.paragraph_format.space_before = Pt(1.5)
            p.paragraph_format.space_after = Pt(1.5)
            p.paragraph_format.line_spacing = 1.15
            add_formatted_runs(p, item_text, base_font_size=10.5)
            i += 1
            continue

        # Numbered list item (1. 2. etc)
        m_num = re.match(r'^(\d+)\.\s+(.*)', stripped)
        if m_num:
            item_text = m_num.group(2)
            p = doc.add_paragraph(style='List Number')
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.line_spacing = 1.15
            add_formatted_runs(p, item_text, base_font_size=10.5)
            i += 1
            continue

        # Standard Paragraph
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.space_after = Pt(5)
        p.paragraph_format.line_spacing = 1.15
        add_formatted_runs(p, stripped, base_font_size=10.5)
        i += 1

    # End of document clean up
    if in_table:
        flush_table(table_lines)
    if in_code_block:
        flush_code_block(code_block_lines)

    # Save document
    doc.save(docx_path)
    print(f"Successfully generated DOCX file at: {docx_path}")

if __name__ == "__main__":
    src_md = "/Users/vansh/Documents/ChatGPT/MENU/docs/Milestone-1_Project_Proposal.md"
    out_docx = "/Users/vansh/Documents/ChatGPT/MENU/docs/Milestone-1_Project_Proposal.docx"
    build_docx(src_md, out_docx)
