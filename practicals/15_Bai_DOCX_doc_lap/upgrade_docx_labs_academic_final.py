# -*- coding: utf-8 -*-
"""
upgrade_docx_labs_academic_final.py
Script rà soát và nâng cấp toàn diện cho toàn bộ 30 tệp Thực hành (.docx) trong 15_Bai_DOCX_doc_lap:
1. Canh lề đều hai bên (Justify / WD_ALIGN_PARAGRAPH.JUSTIFY) cho toàn bộ nội dung văn bản.
2. Format code chuẩn IDE / Text Editor (VS Code Dark Theme #1E1E1E, thanh tiêu đề Mac Header, syntax highlighting cặn kẽ từng từ khóa).
3. Chèn hình ảnh trực quan tương ứng (lab_XX_ui.png) ngay bên cạnh code giao diện ứng dụng kèm chú thích chuẩn học thuật.
"""

import os
import re
import sys
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn, nsdecls

# Đảm bảo stdout hỗ trợ UTF-8
if sys.stdout.encoding != 'utf-8':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass

# Bảng màu VS Code Dark Theme
VSCODE_BG_HEX = "1E1E1E"
VSCODE_HEADER_HEX = "2D3139"
VSCODE_BORDER_HEX = "3C3F44"

COLOR_KEYWORD = RGBColor(197, 134, 192)  # #C586C0 (Purple) / #569CD6
COLOR_TYPE = RGBColor(78, 201, 176)      # #4EC9B0 (Teal)
COLOR_STRING = RGBColor(206, 145, 120)   # #CE9178 (Orange/Peach)
COLOR_COMMENT = RGBColor(106, 153, 85)   # #6A9955 (Green)
COLOR_NUMBER = RGBColor(181, 206, 168)   # #B5CEA8 (Light Green)
COLOR_FUNC = RGBColor(220, 220, 170)     # #DCDCAA (Yellow)
COLOR_PROP = RGBColor(156, 220, 254)     # #9CDCFE (Light Blue)
COLOR_DEFAULT = RGBColor(212, 212, 212)  # #D4D4D4 (Light Gray)
COLOR_NAVY = RGBColor(0, 51, 102)        # #003366 (Title/Caption Navy)

def set_cell_shading(cell, color_hex):
    shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{color_hex}"/>')
    cell._tc.get_or_add_tcPr().append(shading)

def set_cell_margins(cell, top=140, bottom=140, left=200, right=200):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('w:top', top), ('w:bottom', bottom), ('w:left', left), ('w:right', right)]:
        node = OxmlElement(m)
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def set_table_borders(table, color_hex="3C3F44", sz="6"):
    tblPr = table._tbl.tblPr
    borders = parse_xml(f'''
        <w:tblBorders {nsdecls("w")}>
            <w:top w:val="single" w:sz="{sz}" w:space="0" w:color="{color_hex}"/>
            <w:left w:val="single" w:sz="{sz}" w:space="0" w:color="{color_hex}"/>
            <w:bottom w:val="single" w:sz="{sz}" w:space="0" w:color="{color_hex}"/>
            <w:right w:val="single" w:sz="{sz}" w:space="0" w:color="{color_hex}"/>
            <w:insideH w:val="single" w:sz="4" w:space="0" w:color="{color_hex}"/>
            <w:insideV w:val="none"/>
        </w:tblBorders>
    ''')
    tblPr.append(borders)

def tokenize_and_highlight_code_p(p, line_text):
    p.text = ""
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.space_before = Pt(0)
    
    if not line_text or not line_text.strip():
        r = p.add_run(" ")
        r.font.name = "Consolas"
        r.font.size = Pt(10)
        return
        
    # Check comments
    if line_text.strip().startswith("//") or line_text.strip().startswith("#"):
        r = p.add_run(line_text)
        r.font.name = "Consolas"
        r.font.size = Pt(10)
        r.font.italic = True
        r.font.color.rgb = COLOR_COMMENT
        return

    keywords_pattern = r'\b(void|class|extends|implements|with|return|final|const|import|package|override|async|await|var|late|if|else|try|catch|new|required|super|this|get|set|static|true|false|null)\b'
    types_pattern = r'\b(String|int|double|bool|List|Map|Set|Widget|BuildContext|StatelessWidget|StatefulWidget|MaterialApp|Scaffold|Text|Column|Row|Container|Card|Icon|Future|Stream|ChangeNotifier|AppBar|Padding|Center|ThemeData|ElevatedButton|SizedBox|SafeArea|SingleChildScrollView)\b'
    numbers_pattern = r'\b(\d+(\.\d+)?)\b'
    funcs_pattern = r'\b([a-z][a-zA-Z0-9_]*)(?=\()'
    props_pattern = r'\b(title|home|body|child|children|colorScheme|style|debugShowCheckedModeBanner|key|onPressed|mainAxisAlignment|crossAxisAlignment|padding|decoration|size|color|fontWeight|fontSize)\b'
    
    token_regex = re.compile(r"('.*?'|\".*?\"|//.*|\b\w+\b|\s+|[^\w\s])")
    tokens = token_regex.findall(line_text)
    
    for tok in tokens:
        r = p.add_run(tok)
        r.font.name = "Consolas"
        r.font.size = Pt(10)
        
        if tok.startswith("'") or tok.startswith('"'):
            r.font.color.rgb = COLOR_STRING
        elif tok.startswith("//"):
            r.font.color.rgb = COLOR_COMMENT
            r.font.italic = True
        elif re.match(keywords_pattern, tok):
            if tok in ["true", "false", "null"]:
                r.font.color.rgb = COLOR_NUMBER
            elif tok in ["class", "extends", "implements", "with", "return", "import", "package", "override", "async", "await"]:
                r.font.color.rgb = COLOR_KEYWORD
            else:
                r.font.color.rgb = RGBColor(86, 156, 214) # Blue keyword
        elif re.match(types_pattern, tok):
            r.font.color.rgb = COLOR_TYPE
        elif re.match(numbers_pattern, tok):
            r.font.color.rgb = COLOR_NUMBER
        elif re.match(props_pattern, tok):
            r.font.color.rgb = COLOR_PROP
        elif re.match(funcs_pattern, tok) or tok in ["runApp", "main", "build"]:
            r.font.color.rgb = COLOR_FUNC
        else:
            r.font.color.rgb = COLOR_DEFAULT

def create_ide_code_table(doc, code_text, header_label="lib/main.dart"):
    table = doc.add_table(rows=2, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    
    set_table_borders(table, VSCODE_BORDER_HEX)
    
    # Row 0: Mac Header
    cell_hdr = table.rows[0].cells[0]
    set_cell_shading(cell_hdr, VSCODE_HEADER_HEX)
    set_cell_margins(cell_hdr, top=80, bottom=80, left=160, right=160)
    p_hdr = cell_hdr.paragraphs[0]
    p_hdr.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p_hdr.paragraph_format.space_after = Pt(0)
    p_hdr.paragraph_format.space_before = Pt(0)
    r_hdr = p_hdr.add_run(f"🔴  🟡  🟢     {header_label}   —   [Dart / Flutter VS Code Editor]")
    r_hdr.font.name = "Consolas"
    r_hdr.font.size = Pt(9.5)
    r_hdr.font.bold = True
    r_hdr.font.color.rgb = RGBColor(230, 235, 245)
    
    # Row 1: Code Body
    cell_body = table.rows[1].cells[0]
    set_cell_shading(cell_body, VSCODE_BG_HEX)
    set_cell_margins(cell_body, top=140, bottom=140, left=180, right=180)
    
    lines = code_text.split('\n')
    for idx, line in enumerate(lines):
        if idx == 0:
            p = cell_body.paragraphs[0]
        else:
            p = cell_body.add_paragraph()
        tokenize_and_highlight_code_p(p, line)
        
    return table

def format_existing_code_table_as_ide(table):
    set_table_borders(table, VSCODE_BORDER_HEX)
    for row_idx, row in enumerate(table.rows):
        for cell in row.cells:
            # Check if header
            text_cell = cell.text.strip()
            if row_idx == 0 and ("🔴" in text_cell or "lib/" in text_cell or "Tệp:" in text_cell or len(table.rows) > 1 and len(text_cell) < 60):
                set_cell_shading(cell, VSCODE_HEADER_HEX)
                set_cell_margins(cell, top=80, bottom=80, left=160, right=160)
                for p in cell.paragraphs:
                    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                    p.paragraph_format.space_after = Pt(0)
                    for r in p.runs:
                        r.font.name = "Consolas"
                        r.font.size = Pt(9.5)
                        r.font.bold = True
                        r.font.color.rgb = RGBColor(230, 235, 245)
            else:
                set_cell_shading(cell, VSCODE_BG_HEX)
                set_cell_margins(cell, top=140, bottom=140, left=180, right=180)
                lines = text_cell.split('\n')
                # Clear cell paras and rebuild highlight
                p_first = cell.paragraphs[0]
                for p_extra in cell.paragraphs[1:]:
                    p_elem = p_extra._p
                    p_elem.getparent().remove(p_elem)
                for l_idx, line in enumerate(lines):
                    p = cell.paragraphs[0] if l_idx == 0 else cell.add_paragraph()
                    tokenize_and_highlight_code_p(p, line)

def get_lab_number(filename):
    m = re.search(r'Bai_(?:thuc_hanh_)?(\d+)', filename, re.IGNORECASE)
    return int(m.group(1)) if m else 1

def insert_ui_image_after_code(doc, table_element, lab_num):
    img_dir = r"D:\1.TLU\1.2.Teaching\TLU_Bai giang 2026\CSE441_Phat trien ung dung Mobile\06_Thuc_hanh_Labs_15_bai\De_bai_va_Huong_dan\Bo_bai_tap_tong_hop\assets\images"
    img_name = f"lab_{lab_num:02d}_ui.png"
    img_path = os.path.join(img_dir, img_name)
    
    if not os.path.exists(img_path):
        return False
        
    parent = table_element.getparent()
    idx = parent.index(table_element)
    
    # Remove any existing image paragraph or caption paragraph immediately following table_element
    while idx + 1 < len(parent):
        next_elem = parent[idx + 1]
        if next_elem.tag.endswith('p'):
            p_obj = docx.text.paragraph.Paragraph(next_elem, parent)
            # If paragraph contains image run or caption text "Hình ", remove it
            if "Hình " in p_obj.text or any(run._r.xpath('.//w:drawing | .//w:pict') for run in p_obj.runs):
                parent.remove(next_elem)
            else:
                break
        else:
            break
            
    # Create figure paragraph
    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.space_before = Pt(12)
    p_img.paragraph_format.space_after = Pt(4)
    run_img = p_img.add_run()
    try:
        run_img.add_picture(img_path, width=Inches(4.2))
    except Exception as e:
        print(f" [!] Lỗi chèn ảnh {img_name}: {e}")
        return False
        
    # Create caption paragraph
    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cap.paragraph_format.space_before = Pt(2)
    p_cap.paragraph_format.space_after = Pt(16)
    run_cap = p_cap.add_run(f"Hình {lab_num}.1: Giao diện trực quan thực tế của ứng dụng Lab {lab_num:02d} được render từ mã nguồn IDE bên trên")
    run_cap.font.name = "Times New Roman"
    run_cap.font.size = Pt(11)
    run_cap.font.italic = True
    run_cap.font.bold = True
    run_cap.font.color.rgb = COLOR_NAVY
    
    # Move p_img and p_cap right after table_element
    idx_new = parent.index(table_element)
    parent.insert(idx_new + 1, p_img._p)
    parent.insert(idx_new + 2, p_cap._p)
    return True

def process_docx_file(filepath):
    print(f" -> Đang xử lý: {os.path.basename(filepath)} ...", end=" ")
    doc = docx.Document(filepath)
    
    # Extract Lab number from filename (e.g. CSE441_Bai_01.docx -> 1)
    lab_num = 1
    m = re.search(r'Bai[_\s]*(?:thuc_hanh[_\s]*)?(\d+)', os.path.basename(filepath), re.IGNORECASE)
    if m:
        lab_num = int(m.group(1))
        
    # 0. Clean old figure paragraphs and image runs inserted in previous passes to avoid duplicates
    for p in list(doc.paragraphs):
        if "Hình " in p.text and "Giao diện trực quan thực tế" in p.text:
            p._element.getparent().remove(p._element)
        elif any(run._r.xpath('.//w:drawing | .//w:pict') for run in p.runs):
            p._element.getparent().remove(p._element)
            
    # 1. Format all existing tables (`doc.tables`) and paragraphs (`doc.paragraphs`)
    paras_to_replace = []
    for p in doc.paragraphs:
        style_name = p.style.name
        
        # Check if Source Code paragraph -> mark for conversion to IDE table
        if style_name == "Source Code" or ("\n" in p.text and ("import " in p.text or "void main()" in p.text or "flutter create" in p.text or "class " in p.text)):
            paras_to_replace.append(p)
            continue
            
        # Check if normal body paragraph -> Justify
        if not style_name.startswith("Heading") and style_name not in ["Title", "Subtitle", "Caption"] and not p.text.strip().startswith("Hình "):
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            p.paragraph_format.line_spacing = 1.15
            p.paragraph_format.space_after = Pt(6)
            for r in p.runs:
                if not r.font.name or r.font.name != "Consolas":
                    r.font.name = "Times New Roman"
                    if not r.font.size:
                        r.font.size = Pt(13)
                        
    # Replace Source Code paragraphs with IDE tables
    ui_table_created = None
    for p in paras_to_replace:
        code_text = p.text.strip()
        if not code_text:
            continue
            
        header_label = "lib/main.dart"
        if "flutter create" in code_text or "flutter run" in code_text or "git " in code_text:
            header_label = "Terminal — Flutter CLI [PowerShell / Bash]"
        elif "pubspec.yaml" in code_text or "dependencies:" in code_text:
            header_label = "pubspec.yaml — Package Configuration"
        elif "test/" in code_text:
            header_label = "test/widget_test.dart — Unit/Widget Test"
            
        ide_table = create_ide_code_table(doc, code_text, header_label=header_label)
        
        # Move ide_table right where p was
        p._p.addnext(ide_table._tbl)
        p._p.getparent().remove(p._p)
        
        if "Widget build(" in code_text or "runApp(" in code_text or "StatelessWidget" in code_text or "StatefulWidget" in code_text:
            ui_table_created = ide_table
            
    # 2. Process existing tables: justify normal cell text, or format as IDE if code table
    for table in doc.tables:
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        # Check if table contains code
        has_code = False
        for row in table.rows:
            for cell in row.cells:
                if any(clue in cell.text for clue in ["import 'package", "void main()", "class ", "@override", "Widget build(", "flutter create", "flutter run", "dependencies:"]):
                    has_code = True
                    break
            if has_code:
                break
                
        if has_code:
            format_existing_code_table_as_ide(table)
            if any(clue in table.rows[-1].cells[0].text for clue in ["Widget build(", "runApp(", "StatelessWidget", "Scaffold("]):
                ui_table_created = table
        else:
            # Normal table -> justify cell text
            for r_idx, row in enumerate(table.rows):
                for cell in row.cells:
                    for p in cell.paragraphs:
                        if r_idx > 0:
                            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
                            
    # 3. Insert UI image mockup right after the primary UI code table
    if ui_table_created:
        inserted = insert_ui_image_after_code(doc, ui_table_created._tbl, lab_num)
        if inserted:
            print(f"[+Ảnh UI {lab_num:02d}]", end=" ")
    elif len(doc.tables) > 0:
        inserted = insert_ui_image_after_code(doc, doc.tables[-1]._tbl, lab_num)
        if inserted:
            print(f"[+Ảnh UI {lab_num:02d}]", end=" ")
                
    doc.save(filepath)
    print(f"-> HOÀN TẤT ({len(doc.paragraphs)} paras, {len(doc.tables)} tables)")

def main():
    target_dir = r"D:\1.TLU\1.2.Teaching\TLU_Bai giang 2026\CSE441_Phat trien ung dung Mobile\06_Thuc_hanh_Labs_15_bai\De_bai_va_Huong_dan\15_Bai_DOCX_doc_lap"
    docx_files = sorted([f for f in os.listdir(target_dir) if f.endswith(".docx") and not f.startswith("~$")])
    
    print(f"=== BẮT ĐẦU CHUẨN HÓA VÀ NÂNG CẤP {len(docx_files)} TỆP THỰC HÀNH DOCX ===")
    for f in docx_files:
        full_path = os.path.join(target_dir, f)
        try:
            process_docx_file(full_path)
        except Exception as e:
            print(f" [LỖI] Xảy ra lỗi tại tệp {f}: {str(e)}")
            
    print("\n=== HOÀN TẤT TOÀN BỘ 30 TỆP THỰC HÀNH TRONG 15_BAI_DOCX_DOC_LAP ===")

if __name__ == "__main__":
    main()
