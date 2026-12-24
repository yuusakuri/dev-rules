import io
import unittest
import zipfile

import convert
from lxml import etree

NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
W = convert.W
STYLES = f"""<w:styles xmlns:w="{NS}">
<w:docDefaults><w:rPrDefault><w:rPr><w:rFonts w:asciiTheme="minorHAnsi" w:eastAsiaTheme="minorEastAsia"/><w:sz w:val="21"/></w:rPr></w:rPrDefault></w:docDefaults>
<w:style w:type="paragraph" w:styleId="1"><w:name w:val="heading 1"/><w:rPr><w:rFonts w:asciiTheme="majorHAnsi"/></w:rPr></w:style>
<w:style w:type="paragraph" w:styleId="sub"><w:name w:val="Chapter"/><w:basedOn w:val="1"/></w:style>
<w:style w:type="character" w:styleId="ic"><w:name w:val="Inline Code"/></w:style>
</w:styles>"""


def paragraph(text, ppr="", rpr=""):
    return f"<w:p><w:pPr>{ppr}</w:pPr><w:r><w:rPr>{rpr}</w:rPr><w:t>{text}</w:t></w:r></w:p>"


def make_docx(body, extra=None):
    output = io.BytesIO()
    with zipfile.ZipFile(output, "w") as archive:
        archive.writestr("word/document.xml", f'<w:document xmlns:w="{NS}"><w:body>{body}</w:body></w:document>')
        archive.writestr("word/styles.xml", STYLES)
        for name, data in (extra or {}).items():
            archive.writestr(name, data)
    return output.getvalue()


def read_part(docx, name="word/document.xml"):
    with zipfile.ZipFile(io.BytesIO(docx)) as archive:
        return etree.fromstring(archive.read(name))


class SetDocxFontsTest(unittest.TestCase):
    def convert(self, body, font=convert.SANS, extra=None):
        return convert.set_docx_fonts(make_docx(body, extra), convert.Fonts(font))

    def run_fonts(self, docx):
        return [
            (r.find(f"{W}rPr/{W}rFonts").get(W + "ascii"), r.find(f"{W}rPr/{W}rFonts").get(W + "eastAsia"))
            for r in read_part(docx).iter(W + "r")
        ]

    def test_sets_fonts_by_kind_of_text(self):
        docx = self.convert(
            paragraph("本文", rpr='<w:rFonts w:ascii="ＭＳ 明朝" w:eastAsia="ＭＳ 明朝"/>')
            + paragraph("見出し", '<w:pStyle w:val="1"/>')
            + paragraph("章", '<w:pStyle w:val="sub"/>')
            + paragraph("code", rpr='<w:rStyle w:val="ic"/>')
            + paragraph("code", rpr='<w:rFonts w:ascii="Consolas"/>'),
            convert.SERIF,
        )
        self.assertEqual(
            self.run_fonts(docx),
            [
                (convert.SERIF, convert.SERIF),
                (convert.SANS, convert.SANS),
                (convert.SANS, convert.SANS),
                (convert.CODE, convert.SANS),
                (convert.CODE, convert.SANS),
            ],
        )

    def test_keeps_text_and_other_formatting(self):
        docx = self.convert(paragraph("本文", '<w:jc w:val="center"/>', '<w:rStyle w:val="ic"/><w:b/><w:sz w:val="40"/>'))
        part = read_part(docx)
        self.assertEqual("".join(part.itertext()), "本文")
        self.assertEqual(part.find(f".//{W}jc").get(W + "val"), "center")
        self.assertEqual(
            [child.tag for child in part.find(f".//{W}r/{W}rPr")],
            [W + "rStyle", W + "rFonts", W + "b", W + "sz"],
        )

    def test_removes_theme_fonts(self):
        docx = self.convert(paragraph("本文", rpr='<w:rFonts w:asciiTheme="minorHAnsi" w:eastAsiaTheme="minorEastAsia"/>'))
        for name in ("word/document.xml", "word/styles.xml"):
            for fonts in read_part(docx, name).iter(W + "rFonts"):
                self.assertFalse([key for key in fonts.attrib if key.endswith("Theme") or key.endswith("cstheme")])

    def test_replaces_symbol_font_bullets(self):
        numbering = (
            f'<w:numbering xmlns:w="{NS}"><w:abstractNum><w:lvl><w:lvlText w:val="\uf0b7"/>'
            '<w:rPr><w:rFonts w:ascii="Symbol" w:hAnsi="Symbol"/></w:rPr></w:lvl></w:abstractNum></w:numbering>'
        )
        docx = self.convert(paragraph("項目"), extra={"word/numbering.xml": numbering})
        level = read_part(docx, "word/numbering.xml").find(f".//{W}lvl")
        self.assertEqual(level.find(W + "lvlText").get(W + "val"), "•")
        self.assertEqual(level.find(f"{W}rPr/{W}rFonts").get(W + "ascii"), convert.SANS)

    def test_keeps_symbol_font_text(self):
        docx = self.convert(paragraph("\uf0fc", rpr='<w:rFonts w:ascii="Wingdings" w:hAnsi="Wingdings"/>'))
        self.assertEqual(self.run_fonts(docx), [("Wingdings", None)])

    def test_rejects_a_file_without_a_document(self):
        output = io.BytesIO()
        with zipfile.ZipFile(output, "w") as archive:
            archive.writestr("other.txt", "")
        with self.assertRaises(ValueError):
            convert.set_docx_fonts(output.getvalue(), convert.Fonts(convert.SANS))


if __name__ == "__main__":
    unittest.main()
