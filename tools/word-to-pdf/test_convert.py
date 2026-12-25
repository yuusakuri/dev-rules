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
<w:style w:type="character" w:styleId="mark"><w:name w:val="Mark"/><w:rPr><w:rFonts w:ascii="Wingdings" w:hAnsi="Wingdings"/></w:rPr></w:style>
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
        return convert.set_docx_fonts(make_docx(body, extra), convert.Fonts(font))[0]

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

    def test_replaces_symbol_font_text(self):
        direct = '<w:rFonts w:ascii="Wingdings" w:hAnsi="Wingdings"/>'
        docx = self.convert(
            paragraph("\uf0fc済", rpr=direct)
            + paragraph("\uf0e0", rpr='<w:rStyle w:val="mark"/>')
            + paragraph("\uf061", rpr='<w:rFonts w:ascii="Symbol" w:hAnsi="Symbol"/>')
            + '<w:p><w:r><w:t>前</w:t><w:sym w:font="Wingdings" w:char="F0FE"/><w:t>後</w:t></w:r></w:p>'
        )
        self.assertEqual("".join(read_part(docx).itertext()), "✓済🡪α前🗹後")
        body, symbol = (convert.SANS, convert.SANS), ("Noto Sans Symbols2", "Noto Sans Symbols2")
        self.assertEqual(self.run_fonts(docx), [symbol, body, symbol, body, body, symbol, body])

    def test_keeps_the_symbol_font_of_unknown_symbols(self):
        docx = self.convert(
            paragraph("\uf0ff", rpr='<w:rStyle w:val="mark"/>')
            + '<w:p><w:r><w:sym w:font="Webdings" w:char="F061"/></w:r></w:p>'
        )
        self.assertEqual(self.run_fonts(docx)[0][0], "Wingdings")
        self.assertEqual(read_part(docx).find(f".//{W}sym").get(W + "font"), "Webdings")

    def test_keeps_text_of_a_run_that_overrides_a_symbol_style(self):
        docx = self.convert(paragraph("abc", rpr='<w:rStyle w:val="mark"/><w:rFonts w:ascii="Arial" w:hAnsi="Arial"/>'))
        self.assertEqual("".join(read_part(docx).itertext()), "abc")
        self.assertEqual(self.run_fonts(docx), [(convert.SANS, convert.SANS)])

    def test_uses_the_outline_level_of_a_paragraph(self):
        docx = self.convert(
            paragraph("見出し", '<w:outlineLvl w:val="0"/>') + paragraph("本文", '<w:outlineLvl w:val="9"/>'), convert.SERIF
        )
        self.assertEqual(self.run_fonts(docx), [(convert.SANS, convert.SANS), (convert.SERIF, convert.SERIF)])

    def test_replaces_symbols_in_shapes(self):
        def run(text, font):
            return f'<a:r><a:rPr><a:latin typeface="{font}"/><a:sym typeface="{font}"/></a:rPr><a:t>{text}</a:t></a:r>'

        shape = f'<a:p xmlns:a="{convert.A[1:-1]}">' + run("\uf0fc", "Wingdings") + run("\uf061", "Webdings") + "</a:p>"
        part = read_part(self.convert(paragraph("本文"), extra={"word/charts/chart1.xml": shape}), "word/charts/chart1.xml")
        self.assertEqual("".join(part.itertext()), "✓\uf061")
        self.assertEqual(
            [element.get("typeface") for element in part.iter(convert.A + "latin")], ["Noto Sans Symbols2", "Webdings"]
        )

    def test_updates_only_an_outdated_table_of_contents(self):
        cases = (
            ("true", "", "<w:tab/><w:t>1</w:t>", True),
            ("false", "", "<w:tab/>", True),
            ("false", "", "", True),
            ("false", "", "<w:tab/><w:t>1</w:t>", False),
            ("false", "\\n", "", False),
            ("false", '\\p " "', "<w:t> 1</w:t>", False),
        )
        for dirty, switch, page, updated in cases:
            field = (
                f'<w:p><w:r><w:fldChar w:fldCharType="begin" w:dirty="{dirty}"/>'
                f'<w:instrText> TOC \\o "1-3" {switch} </w:instrText><w:fldChar w:fldCharType="separate"/></w:r>'
                f"<w:r><w:t>章</w:t>{page}</w:r></w:p>"
            )
            docx, update_toc = convert.set_docx_fonts(make_docx(field), convert.Fonts(convert.SANS))
            outline = read_part(docx, "word/styles.xml").find(f'.//{W}style[@{W}styleId="1"]/{W}pPr/{W}outlineLvl')
            self.assertEqual(update_toc, updated)
            self.assertEqual(outline is not None, updated)

    def test_rejects_a_file_without_a_document(self):
        output = io.BytesIO()
        with zipfile.ZipFile(output, "w") as archive:
            archive.writestr("other.txt", "")
        with self.assertRaises(ValueError):
            convert.set_docx_fonts(output.getvalue(), convert.Fonts(convert.SANS))


if __name__ == "__main__":
    unittest.main()
