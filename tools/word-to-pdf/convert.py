#!/usr/bin/env python3
"""Reads a DOCX from stdin, sets its fonts, and writes the PDF made by Gotenberg to stdout."""

import argparse
import io
import sys
import urllib.error
import urllib.request
import uuid
import zipfile

from lxml import etree

GOTENBERG_URL = "http://localhost:3000/forms/libreoffice/convert"
SANS = "Noto Sans CJK JP"
SERIF = "Noto Serif CJK JP"
CODE = "Monaspace Neon"

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
CODE_FONT_WORDS = ("mono", "consolas", "courier", "menlo", "monaco", "cascadia", "source code")
CODE_STYLE_WORDS = ("code", "preformatted", "verbatim", "コード")
HEADING_STYLE_WORDS = ("heading", "title", "見出し", "表題")
SYMBOL_FONTS = ("symbol", "wingdings", "webdings")
# Private-use characters that symbol fonts use for list bullets.
BULLETS = {"\uf0b7": "•", "\uf0a7": "▪", "\uf0d8": "➢", "\uf0fc": "✓", "\uf06c": "●", "\uf06e": "■"}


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
    rfonts = None if rpr is None else rpr.find(W + "rFonts")
    return None if rfonts is None else rfonts.get(W + "ascii") or rfonts.get(W + "hAnsi")


def is_code_font(name):
    return name is not None and any(word in name.lower() for word in CODE_FONT_WORDS)


def is_symbol_font(name):
    return name is not None and name.lower().startswith(SYMBOL_FONTS)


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
        if any(word in name for word in HEADING_STYLE_WORDS) or style.find(f"{W}pPr/{W}outlineLvl") is not None:
            return "heading"
        parent = style.find(W + "basedOn")
        return None if parent is None else kind(parent.get(W + "val"), (*seen, style_id))

    return {style_id: kind(style_id) for style_id in by_id}


def set_style_fonts(styles, kinds, fonts):
    for rpr in styles.iterfind(f"{W}docDefaults/{W}rPrDefault/{W}rPr"):
        set_fonts(rpr, fonts.body)
    for style in styles.iter(W + "style"):
        kind = kinds[style.get(W + "styleId")] or "body"
        for rpr in style.iter(W + "rPr"):
            if rpr.find(W + "rFonts") is not None:
                set_fonts(rpr, getattr(fonts, kind))


def set_text_fonts(part, kinds, fonts):
    def style_kind(properties, tag):
        style = None if properties is None else properties.find(W + tag)
        return None if style is None else kinds.get(style.get(W + "val"))

    for paragraph in part.iter(W + "p"):
        ppr = paragraph.find(W + "pPr")
        paragraph_kind = style_kind(ppr, "pStyle")
        if ppr is not None and ppr.find(W + "rPr") is not None:
            set_fonts(ppr.find(W + "rPr"), getattr(fonts, paragraph_kind or "body"))
    for run in part.iter(W + "r"):
        rpr = run.find(W + "rPr")
        if is_symbol_font(latin_font(rpr)):
            continue
        if rpr is None:
            rpr = etree.Element(W + "rPr")
            run.insert(0, rpr)
        paragraph = next(run.iterancestors(W + "p"), None)
        paragraph_kind = None if paragraph is None else style_kind(paragraph.find(W + "pPr"), "pStyle")
        run_kind = "code" if is_code_font(latin_font(rpr)) else style_kind(rpr, "rStyle")
        set_fonts(rpr, getattr(fonts, run_kind or paragraph_kind or "body"))


def set_numbering_fonts(numbering, fonts):
    for level in numbering.iter(W + "lvl"):
        rpr = level.find(W + "rPr")
        if rpr is None or rpr.find(W + "rFonts") is None:
            continue
        text = level.find(W + "lvlText")
        if is_symbol_font(latin_font(rpr)) and text is not None:
            value = text.get(W + "val", "")
            text.set(W + "val", "".join(BULLETS.get(c, "•" if "\uf000" <= c <= "\uf0ff" else c) for c in value))
        set_fonts(rpr, fonts.body)


def set_drawing_fonts(part, fonts):
    """Sets the fonts of theme, chart and shape text."""
    for tag, font in (("latin", fonts.body[0]), ("ea", fonts.body[1])):
        for element in part.iter(A + tag):
            element.set("typeface", font)


def set_docx_fonts(docx, fonts):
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
        kinds = {} if styles is None else read_style_kinds(styles)
        for name, part in parts.items():
            if name == "word/styles.xml":
                set_style_fonts(part, kinds, fonts)
            elif name == "word/numbering.xml":
                set_numbering_fonts(part, fonts)
            else:
                set_text_fonts(part, kinds, fonts)
            set_drawing_fonts(part, fonts)
        for item in source.infolist():
            part = parts.get(item.filename)
            data = source.read(item) if part is None else etree.tostring(
                part, xml_declaration=True, encoding="UTF-8", standalone=True
            )
            target.writestr(item, data)
    return output.getvalue()


def convert(docx):
    boundary = uuid.uuid4().hex
    # updateIndexes would rebuild the table of contents saved by Word, sometimes leaving it empty.
    fields = {"locale": "ja-JP", "failOnMissingFonts": "true", "updateIndexes": "false"}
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
        pdf = convert(set_docx_fonts(sys.stdin.buffer.read(), fonts))
    except (ValueError, zipfile.BadZipFile, etree.XMLSyntaxError) as error:
        sys.exit(f"The input is not a valid DOCX file: {error}")
    except urllib.error.HTTPError as error:
        sys.exit(f"Gotenberg returned HTTP {error.code}: {error.read().decode(errors='replace')}")
    except urllib.error.URLError as error:
        sys.exit(f"Cannot connect to Gotenberg: {error.reason}")
    sys.stdout.buffer.write(pdf)


if __name__ == "__main__":
    main()
