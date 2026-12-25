#!/usr/bin/env python3
"""Reads a DOCX from stdin, sets its fonts, and writes the PDF made by Gotenberg to stdout."""

import argparse
import copy
import io
import itertools
import re
import sys
import urllib.error
import urllib.request
import uuid
import zipfile

import symbols
from lxml import etree

GOTENBERG_URL = "http://localhost:3000/forms/libreoffice/convert"
SANS = "Noto Sans CJK JP"
SERIF = "Noto Serif CJK JP"
CODE = "Monaspace Neon"

XML_SPACE = "{http://www.w3.org/XML/1998/namespace}space"
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
CODE_FONT_WORDS = ("mono", "consolas", "courier", "menlo", "monaco", "cascadia", "source code")
CODE_STYLE_WORDS = ("code", "preformatted", "verbatim", "コード")
HEADING_STYLE_WORDS = ("heading", "title", "見出し", "表題")
SYMBOL_FONTS = ("symbol", "wingdings", "webdings")


class Fonts:
    """Font names for each kind of text: (Latin, Japanese)."""

    def __init__(self, body):
        self.body = (body, body)
        self.heading = (SANS, SANS)
        self.code = (CODE, SANS)


def set_fonts(rpr, fonts):
    """Sets explicit font names on a w:rPr and removes theme fonts, which take priority over them."""
    rfonts = rpr.find(W + "rFonts")
    if rfonts is None:
        rfonts = etree.Element(W + "rFonts")
        # The schema requires w:rFonts to follow w:rStyle and precede everything else.
        rpr.insert(1 if rpr.find(W + "rStyle") is not None else 0, rfonts)
    for name in ("asciiTheme", "hAnsiTheme", "eastAsiaTheme", "cstheme"):
        rfonts.attrib.pop(W + name, None)
    latin, japanese = fonts
    for name, font in (("ascii", latin), ("hAnsi", latin), ("eastAsia", japanese), ("cs", latin)):
        rfonts.set(W + name, font)


def latin_font(rpr):
    """Returns the font name, "" for a theme font, or None if no font is set."""
    rfonts = None if rpr is None else rpr.find(W + "rFonts")
    if rfonts is None:
        return None
    if rfonts.get(W + "asciiTheme") or rfonts.get(W + "hAnsiTheme"):
        return ""
    names = [name for name in (rfonts.get(W + "ascii"), rfonts.get(W + "hAnsi")) if name]
    return next(filter(is_symbol_font, names), names[0] if names else None)


def is_code_font(name):
    return name is not None and any(word in name.lower() for word in CODE_FONT_WORDS)


def is_symbol_font(name):
    return name is not None and name.lower().startswith(SYMBOL_FONTS)


def is_heading_level(ppr):
    """Whether the outline level is a heading. Level 9 means body text."""
    level = None if ppr is None else ppr.find(W + "outlineLvl")
    return level is not None and level.get(W + "val") != "9"


def read_style_kinds(styles):
    """Returns {style ID: "code" | "heading" | None}, following w:basedOn."""
    by_id = {style.get(W + "styleId"): style for style in styles.iter(W + "style")}

    def kind(style_id, seen=()):
        style = by_id.get(style_id)
        if style is None or style_id in seen:
            return None
        name = style.find(W + "name")
        name = "" if name is None else name.get(W + "val", "").lower()
        font = latin_font(style.find(W + "rPr"))
        if any(word in name for word in CODE_STYLE_WORDS) or is_code_font(font):
            return "code"
        if any(word in name for word in HEADING_STYLE_WORDS) or is_heading_level(style.find(W + "pPr")):
            return "heading"
        parent = style.find(W + "basedOn")
        return None if parent is None else kind(parent.get(W + "val"), (*seen, style_id))

    return {style_id: kind(style_id) for style_id in by_id}


def read_style_fonts(styles):
    """Returns {style ID: font name | None}, following w:basedOn."""
    by_id = {style.get(W + "styleId"): style for style in styles.iter(W + "style")}

    def font(style_id, seen=()):
        style = by_id.get(style_id)
        if style is None or style_id in seen:
            return None
        name = latin_font(style.find(W + "rPr"))
        if name is not None:
            return name
        parent = style.find(W + "basedOn")
        return None if parent is None else font(parent.get(W + "val"), (*seen, style_id))

    return {style_id: font(style_id) for style_id in by_id}


def set_style_fonts(styles, kinds, fonts):
    for rpr in styles.iterfind(f"{W}docDefaults/{W}rPrDefault/{W}rPr"):
        set_fonts(rpr, fonts.body)
    for style in styles.iter(W + "style"):
        kind = kinds[style.get(W + "styleId")] or "body"
        for rpr in style.iter(W + "rPr"):
            if rpr.find(W + "rFonts") is not None:
                set_fonts(rpr, getattr(fonts, kind))


def replace_symbols(run, font):
    """Replaces symbols with Unicode text and splits the run by display font.

    Word writes a symbol as text in a symbol font or as w:sym. Returns [(display font | None, run)],
    or None if text in the symbol font cannot be converted.
    """
    pieces = []
    for child in run:
        converted = None
        if child.tag == W + "sym":
            converted = symbols.to_unicode(chr(int(child.get(W + "char"), 16)), child.get(W + "font"))
        elif child.tag == W + "t" and is_symbol_font(font):
            converted = symbols.to_unicode(child.text or "", font)
            if converted is None:
                return None
        if converted is None:
            if child.tag != W + "rPr":
                pieces.append((None, child))
            continue
        for name, value in converted:
            text = etree.Element(W + "t", {XML_SPACE: "preserve"})
            text.text = value
            pieces.append((name, text))
    runs = []
    for name, group in itertools.groupby(pieces, lambda piece: piece[0]):
        part = etree.Element(run.tag, run.attrib)
        part.append(copy.deepcopy(run.find(W + "rPr")))
        part.extend([element for _, element in group])
        runs.append((name, part))
    if not runs:
        return [(None, run)]
    for _, part in runs:
        run.addprevious(part)
    run.getparent().remove(run)
    return runs


def needs_toc_update(document):
    """Whether a table of contents is marked as out of date or lacks page numbers."""
    for paragraph in document.iter(W + "p"):
        instructions = [text.text or "" for text in paragraph.iter(W + "instrText")]
        instructions += [field.get(W + "instr", "") for field in paragraph.iter(W + "fldSimple")]
        if not any(text.split()[:1] == ["TOC"] for text in instructions):
            continue
        if any(field.get(W + "dirty") in ("1", "true", "on") for field in paragraph.iter(W + "fldChar", W + "fldSimple")):
            return True
        # The \n switch omits page numbers and \p replaces the tab before them.
        if re.search(r"\\[np]\b", "".join(instructions), re.IGNORECASE):
            continue
        # The page number of the first entry follows a tab.
        text = "".join(
            "\t" if element.tag == W + "tab" else element.text or ""
            for run in paragraph.iter(W + "r")
            for element in run.iter(W + "tab", W + "t")
        )
        _, tab, page = text.rpartition("\t")
        if text.strip() and not (tab and page.strip()):
            return True
    return False


def set_outline_levels(styles):
    """Sets the outline level of the built-in heading styles. LibreOffice needs it to build a table of contents."""
    for style in styles.iter(W + "style"):
        name = style.find(W + "name")
        match = re.fullmatch(r"heading ([1-9])", "" if name is None else name.get(W + "val", "").lower())
        ppr = style.find(W + "pPr")
        if match is None or (ppr is not None and ppr.find(W + "outlineLvl") is not None):
            continue
        if ppr is None:
            ppr = etree.Element(W + "pPr")
            rpr = style.find(W + "rPr")
            style.append(ppr) if rpr is None else rpr.addprevious(ppr)
        etree.SubElement(ppr, W + "outlineLvl").set(W + "val", str(int(match[1]) - 1))


def set_text_fonts(part, kinds, style_fonts, fonts):
    def style_id(properties, tag):
        style = None if properties is None else properties.find(W + tag)
        return None if style is None else style.get(W + "val")

    def paragraph_kind(ppr):
        return kinds.get(style_id(ppr, "pStyle")) or ("heading" if is_heading_level(ppr) else "body")

    for ppr in part.iter(W + "pPr"):
        if ppr.find(W + "rPr") is not None:
            set_fonts(ppr.find(W + "rPr"), getattr(fonts, paragraph_kind(ppr)))
    for run in list(part.iter(W + "r")):
        rpr = run.find(W + "rPr")
        if rpr is None:
            rpr = etree.Element(W + "rPr")
            run.insert(0, rpr)
        paragraph = next(run.iterancestors(W + "p"), None)
        ppr = None if paragraph is None else paragraph.find(W + "pPr")
        run_style = style_id(rpr, "rStyle")
        names = (latin_font(rpr), style_fonts.get(run_style), style_fonts.get(style_id(ppr, "pStyle")))
        font = next((name for name in names if name is not None), None)
        run_kind = "code" if is_code_font(latin_font(rpr)) else kinds.get(run_style)
        kind_fonts = getattr(fonts, run_kind or paragraph_kind(ppr))
        if run.find(W + "sym") is None and not is_symbol_font(font):
            set_fonts(rpr, kind_fonts)
            continue
        runs = replace_symbols(run, font)
        if runs is None:
            # Gotenberg reports this font as missing instead of showing wrong characters.
            set_fonts(rpr, (font, fonts.body[1]))
            continue
        for display_font, symbol_run in runs:
            set_fonts(symbol_run.find(W + "rPr"), kind_fonts if display_font is None else (display_font, display_font))


def set_numbering_fonts(numbering, fonts):
    for level in numbering.iter(W + "lvl"):
        rpr = level.find(W + "rPr")
        if rpr is None or rpr.find(W + "rFonts") is None:
            continue
        text = level.find(W + "lvlText")
        font = latin_font(rpr)
        display_font = None
        value = "" if text is None else text.get(W + "val", "")
        # "%1" stands for a number, so it is not a symbol.
        if is_symbol_font(font) and value and "%" not in value:
            # A bullet without a Unicode equivalent only marks an item, so any bullet will do.
            converted = symbols.to_unicode(value, font) or [(None, "•")]
            display_font = converted[0][0]
            text.set(W + "val", "".join(item[1] for item in converted))
        set_fonts(rpr, fonts.body if display_font is None else (display_font, display_font))


def set_drawing_fonts(part, fonts):
    """Sets the fonts of theme, chart and shape text."""
    symbol_fonts = []
    for run in part.iter(A + "r"):
        names = [font.get("typeface", "") for tag in ("latin", "sym") for font in run.iterfind(f"{A}rPr/{A}{tag}")]
        font = next(filter(is_symbol_font, names), None)
        text = run.find(A + "t")
        if font is None or text is None:
            continue
        converted = symbols.to_unicode(text.text or "", font)
        elements = [element for tag in ("latin", "ea", "sym") for element in run.iterfind(f"{A}rPr/{A}{tag}")]
        if converted is not None:
            text.text = "".join(item[1] for item in converted)
            font = next((name for name, _ in converted if name), fonts.body[0])
        # Without a conversion, the symbol font stays so that Gotenberg reports it as missing.
        symbol_fonts += [(element, font) for element in elements]
    for tag, font in (("latin", fonts.body[0]), ("ea", fonts.body[1])):
        for element in part.iter(A + tag):
            element.set("typeface", font)
    for element, font in symbol_fonts:
        element.set("typeface", font)


def set_docx_fonts(docx, fonts):
    """Returns (DOCX with the fonts set, whether its table of contents needs an update)."""
    output = io.BytesIO()
    with zipfile.ZipFile(io.BytesIO(docx)) as source, zipfile.ZipFile(output, "w", zipfile.ZIP_DEFLATED) as target:
        parser = etree.XMLParser(resolve_entities=False, no_network=True)
        parts = {
            name: etree.fromstring(source.read(name), parser)
            for name in source.namelist()
            if name.startswith("word/") and name.endswith(".xml")
        }
        if "word/document.xml" not in parts:
            raise ValueError("word/document.xml is missing")
        styles = parts.get("word/styles.xml")
        update_toc = needs_toc_update(parts["word/document.xml"])
        if update_toc and styles is not None:
            set_outline_levels(styles)
        kinds = {} if styles is None else read_style_kinds(styles)
        style_fonts = {} if styles is None else read_style_fonts(styles)
        for name, part in parts.items():
            if name == "word/styles.xml":
                set_style_fonts(part, kinds, fonts)
            elif name == "word/numbering.xml":
                set_numbering_fonts(part, fonts)
            else:
                set_text_fonts(part, kinds, style_fonts, fonts)
            set_drawing_fonts(part, fonts)
        for item in source.infolist():
            part = parts.get(item.filename)
            data = source.read(item) if part is None else etree.tostring(
                part, xml_declaration=True, encoding="UTF-8", standalone=True
            )
            target.writestr(item, data)
    return output.getvalue(), update_toc


def convert(docx, update_toc):
    boundary = uuid.uuid4().hex
    # A table of contents that Word has updated is kept as it is.
    fields = {"locale": "ja-JP", "failOnMissingFonts": "true", "updateIndexes": "true" if update_toc else "false"}
    body = b"".join(
        f'--{boundary}\r\nContent-Disposition: form-data; name="{name}"\r\n\r\n{value}\r\n'.encode()
        for name, value in fields.items()
    )
    body += (
        f'--{boundary}\r\nContent-Disposition: form-data; name="files"; filename="document.docx"\r\n'
        "Content-Type: application/octet-stream\r\n\r\n"
    ).encode()
    body += docx + f"\r\n--{boundary}--\r\n".encode()
    request = urllib.request.Request(
        GOTENBERG_URL, body, {"Content-Type": f"multipart/form-data; boundary={boundary}"}
    )
    with urllib.request.urlopen(request) as response:
        return response.read()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--body-font", choices=("sans", "serif"), default="sans")
    arguments = parser.parse_args()
    fonts = Fonts(SERIF if arguments.body_font == "serif" else SANS)
    try:
        pdf = convert(*set_docx_fonts(sys.stdin.buffer.read(), fonts))
    except (ValueError, zipfile.BadZipFile, etree.XMLSyntaxError) as error:
        sys.exit(f"The input is not a valid DOCX file: {error}")
    except urllib.error.HTTPError as error:
        sys.exit(f"Gotenberg returned HTTP {error.code}: {error.read().decode(errors='replace')}")
    except urllib.error.URLError as error:
        sys.exit(f"Cannot connect to Gotenberg: {error.reason}")
    sys.stdout.buffer.write(pdf)


if __name__ == "__main__":
    main()
