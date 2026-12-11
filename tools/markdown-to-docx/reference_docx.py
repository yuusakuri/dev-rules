"""Convert Markdown with Pandoc and a reusable DOCX reference document."""

from __future__ import annotations

import argparse
import copy
import json
import io
import hashlib
import re
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any, TypeAlias, cast
from zipfile import ZIP_DEFLATED, ZipFile
from urllib.parse import unquote

W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
Json: TypeAlias = dict[str, Any] | list[Any] | str | int | float | bool | None
NS = {"w": W}
ET.register_namespace("w", W)


def tag(name: str) -> str:
    return f"{{{W}}}{name}"


def xml_bytes(root: ET.Element) -> bytes:
    # Preserve the default namespace expected by package readers.
    if root.tag in {
        "{http://schemas.openxmlformats.org/package/2006/content-types}Types",
        "{http://schemas.openxmlformats.org/package/2006/relationships}Relationships",
    }:
        ET.register_namespace("", root.tag[1:].split("}")[0])
    return cast(bytes, ET.tostring(root, encoding="utf-8", xml_declaration=True))


def remove_provenance(data: bytes) -> bytes:
    root = ET.fromstring(data)
    for parent in root.iter():
        for name in list(parent.attrib):
            local = name.rsplit("}", 1)[-1]
            if local.startswith("rsid") or local in {"paraId", "textId", "Ignorable"}:
                del parent.attrib[name]
        for child in list(parent):
            local = child.tag.rsplit("}", 1)[-1]
            if local in {"rsids", "docId", "docVars", "attachedTemplate"}:
                parent.remove(child)
    return xml_bytes(root)


def sanitized_parts(source: Path) -> dict[str, bytes]:
    with ZipFile(source) as archive:
        parts = {name: archive.read(name) for name in archive.namelist()}
    if "word/document.xml" not in parts or "word/styles.xml" not in parts:
        raise ValueError("Reference document must be a DOCX file")
    if any("vbaProject" in name or "comments" in name for name in parts):
        raise ValueError("Reference document must not contain macros or comments")
    for name, data in list(parts.items()):
        parts[name] = sanitize_part(name, data)
    return parts


def sanitize_part(name: str, data: bytes) -> bytes:
    if name.startswith("docProps/") and name.endswith(".xml"):
        root = ET.fromstring(data)
        for child in list(root):
            if name in {"docProps/core.xml", "docProps/custom.xml"} or child.tag.rsplit("}", 1)[-1] in {
                "Company",
                "Manager",
                "TotalTime",
                "HyperlinkBase",
                "Template",
            }:
                root.remove(child)
        return xml_bytes(root)
    if name.startswith("word/") and name.endswith(".xml"):
        return remove_provenance(data)
    if name.endswith(".rels"):
        root = ET.fromstring(data)
        if any(child.get("TargetMode") == "External" for child in root):
            raise ValueError(
                "Reference document must not contain external relationships"
            )
    return data


def write_archive(target: Path, parts: dict[str, bytes]) -> None:
    with ZipFile(target, "w", ZIP_DEFLATED) as archive:
        for name, data in parts.items():
            archive.writestr(name, data)


def pandoc_reference() -> dict[str, bytes]:
    default = subprocess.run(
        ["pandoc", "--print-default-data-file", "reference.docx"],
        capture_output=True,
        check=True,
    )
    with ZipFile(io.BytesIO(default.stdout)) as archive:
        return {name: archive.read(name) for name in archive.namelist()}


def canonical_style_names(generated: bytes) -> dict[str, str]:
    result = {
        "normal": "Normal",
        "defaultparagraphfont": "DefaultParagraphFont",
        "normaltable": "TableNormal",
        "nolist": "NoList",
    }
    for style in ET.fromstring(generated).findall("w:style", NS):
        name = style.find("w:name", NS)
        if name is not None:
            result[re.sub(r"\s+", "", name.get(tag("val"), "").lower())] = style.get(
                tag("styleId"), ""
            )
    return result


def word_styles(reference: bytes, generated: bytes) -> bytes:
    root = ET.fromstring(reference)
    # Word localizes built-in style IDs. Pandoc's writer uses their English IDs.
    known = canonical_style_names(generated)
    aliases = {}
    for style in root.findall("w:style", NS):
        name = style.find("w:name", NS)
        canonical = (
            known.get(re.sub(r"\s+", "", name.get(tag("val"), "").lower()))
            if name is not None
            else None
        )
        if canonical:
            aliases[style.get(tag("styleId"), "")] = canonical
            style.set(tag("styleId"), canonical)
    for elem in root.iter():
        if elem.tag in {tag("basedOn"), tag("next"), tag("link")}:
            value = elem.get(tag("val"), "")
            elem.set(tag("val"), aliases.get(value, value))
    existing = {style.get(tag("styleId")) for style in root.findall("w:style", NS)}
    for original in ET.fromstring(generated).findall("w:style", NS):
        identity = original.get(tag("styleId"), "")
        if identity in existing:
            continue
        root.append(inherited_style(original))
    return xml_bytes(root)


def inherited_style(original: ET.Element) -> ET.Element:
    identity = original.get(tag("styleId"), "")
    kind = original.get(tag("type"), "paragraph")
    style = ET.Element(tag("style"), {tag("type"): kind, tag("styleId"): identity})
    name = original.find("w:name", NS)
    if name is not None:
        style.append(copy.deepcopy(name))
    if kind == "paragraph":
        ET.SubElement(style, tag("basedOn"), {tag("val"): "Normal"})
        ET.SubElement(style, tag("next"), {tag("val"): "Normal"})
        properties = ET.SubElement(style, tag("pPr"))
        match = re.fullmatch(r"Heading(\d)", identity)
        if match:
            ET.SubElement(properties, tag("keepNext"))
            ET.SubElement(
                properties, tag("outlineLvl"), {tag("val"): str(int(match[1]) - 1)}
            )
        if identity.startswith("Heading") or identity in {"Title", "TOCHeading"}:
            ET.SubElement(ET.SubElement(style, tag("rPr")), tag("b"))
    elif kind == "character":
        ET.SubElement(style, tag("basedOn"), {tag("val"): "DefaultParagraphFont"})
    elif kind == "table":
        ET.SubElement(style, tag("basedOn"), {tag("val"): "TableNormal"})
    return style


def page_area(parts: dict[str, bytes]) -> tuple[float, float]:
    root = ET.fromstring(parts["word/document.xml"])
    section = root.find(".//w:sectPr", NS)
    if section is None:
        return (6.0, 8.0)
    size = section.find("w:pgSz", NS)
    margins = section.find("w:pgMar", NS)
    if size is None or margins is None:
        return (6.0, 8.0)
    width = int(size.get(tag("w"), "11906")) - sum(
        int(margins.get(tag(key), "1440")) for key in ("left", "right")
    )
    height = int(size.get(tag("h"), "16838")) - sum(
        int(margins.get(tag(key), "1440")) for key in ("top", "bottom")
    )
    return width / 1440, max(1, height / 1440 - 1)


def image_dimensions(source: Path) -> tuple[float, float]:
    data = source.read_bytes()
    if source.suffix.lower() == ".svg":
        root = ET.fromstring(data)
        view = root.get("viewBox", "").replace(",", " ").split()
        if len(view) == 4:
            return float(view[2]), float(view[3])
        return float(re.sub(r"[^0-9.]", "", root.get("width", "1"))), float(
            re.sub(r"[^0-9.]", "", root.get("height", "1"))
        )
    if data.startswith(b"\x89PNG\r\n\x1a\n"):
        return int.from_bytes(data[16:20]), int.from_bytes(data[20:24])
    helper = Path(__file__).with_name("image-dimensions.mjs")
    result = subprocess.run(
        ["node", str(helper), str(source)], capture_output=True, check=True
    )
    size = json.loads(result.stdout)
    return float(size["width"]), float(size["height"])


def transform(value: Json, directory: Path, area: tuple[float, float]) -> Json:
    if isinstance(value, list):
        result: list[Json] = []
        for item in value:
            changed = transform(item, directory, area)
            if changed is not None or not isinstance(item, dict):
                result.extend(
                    changed
                    if isinstance(item, dict) and isinstance(changed, list)
                    else [changed]
                )
        return result
    if not isinstance(value, dict):
        return value
    return transform_node(value, directory, area)


def transform_node(
    value: dict[str, Any], directory: Path, area: tuple[float, float]
) -> Json:
    kind = value.get("t")
    content: Any = value.get("c")
    if kind in {"RawInline", "RawBlock"} and content[0] == "html":
        raw = content[1].strip()
        if re.fullmatch(r"<br\s*/?>", raw, re.I):
            return {"t": "LineBreak"}
        if re.fullmatch(r"(?:<!--[\s\S]*?-->|</?a\b[^>]*>)*", raw):
            return None
        raise ValueError(f"Unsupported raw HTML: {raw[:80]}")
    if kind == "Link" and content[2][0].startswith("#"):
        return transform(content[1], directory, area)
    if kind == "Image":
        transform_image(content, directory, area)
    if kind == "Header":
        content[0] = max(1, content[0] - 1)
    return {key: transform(child, directory, area) for key, child in value.items()}


def transform_image(
    content: list[Any], directory: Path, area: tuple[float, float]
) -> None:
    source = Path(unquote(content[2][0]))
    if not source.is_absolute():
        source = directory / source
    vector = source.with_suffix(".svg")
    if vector.is_file():
        source = vector
    if not source.is_file():
        raise ValueError(f"Image must be a local file: {source}")
    content[2][0] = str(source.resolve())
    width, height = image_dimensions(source)
    if width <= 0 or height <= 0:
        raise ValueError(f"Invalid image size: {source}")
    target_width = min(area[0], area[1] * width / height)
    content[0][2] = [
        [key, val] for key, val in content[0][2] if key not in {"width", "height"}
    ] + [
        ["width", f"{target_width:.4f}in"],
        ["height", f"{target_width * height / width:.4f}in"],
    ]


def apply_word_reference(target: Path, reference: dict[str, bytes]) -> None:
    with ZipFile(target) as archive:
        parts = {name: archive.read(name) for name in archive.namelist()}
    parts["word/styles.xml"] = word_styles(
        reference["word/styles.xml"], parts["word/styles.xml"]
    )
    for name in ("word/theme/theme1.xml", "word/fontTable.xml"):
        if name in reference:
            parts[name] = reference[name]
    root = ET.fromstring(remove_provenance(parts["word/document.xml"]))
    apply_page_geometry(root, reference["word/document.xml"])
    for properties in root.findall(".//w:rPr", NS):
        for child in list(properties):
            if child.tag in {
                tag("rFonts"),
                tag("color"),
                tag("sz"),
                tag("szCs"),
                tag("shd"),
            }:
                properties.remove(child)
    # Plain Word tables: retain cell structure, remove writer-specific color fills.
    remove_shading(root)
    parts["word/document.xml"] = xml_bytes(root)
    write_archive(target, parts)


def remove_shading(root: ET.Element) -> None:
    for parent in root.iter():
        for child in list(parent):
            if child.tag == tag("shd"):
                parent.remove(child)


def apply_page_geometry(root: ET.Element, reference_body: bytes) -> None:
    reference_section = ET.fromstring(reference_body).find(".//w:sectPr", NS)
    if reference_section is None:
        return
    for section in root.findall(".//w:sectPr", NS):
        for key in ("pgSz", "pgMar", "docGrid"):
            current = section.find("w:" + key, NS)
            position = section_setting_position(section, key)
            if current is not None:
                section.remove(current)
            setting = reference_section.find("w:" + key, NS)
            if setting is not None:
                section.insert(position, copy.deepcopy(setting))


def section_setting_position(section: ET.Element, key: str) -> int:
    # CT_SectPr is a sequence; replacing page geometry must retain its order.
    order = (
        "headerReference",
        "footerReference",
        "footnotePr",
        "endnotePr",
        "type",
        "pgSz",
        "pgMar",
        "paperSrc",
        "pgBorders",
        "lnNumType",
        "pgNumType",
        "cols",
        "formProt",
        "vAlign",
        "noEndnote",
        "titlePg",
        "textDirection",
        "bidi",
        "rtlGutter",
        "docGrid",
        "printerSettings",
        "sectPrChange",
    )
    ranks = {tag(name): index for index, name in enumerate(order)}
    return next(
        (
            index
            for index, child in enumerate(section)
            if ranks.get(child.tag, len(order)) >= order.index(key)
        ),
        len(section),
    )


def table_grid(styles: bytes) -> ET.Element | None:
    root = ET.fromstring(styles)
    return root.find("w:style[@w:styleId='Table']/w:tblPr/w:tblBorders", NS)


def apply_table_grid(body: ET.Element, borders: ET.Element) -> None:
    following = {
        tag(name)
        for name in (
            "shd", "tblLayout", "tblCellMar", "tblLook",
            "tblCaption", "tblDescription", "tblPrChange",
        )
    }
    for table in body.findall(".//w:tbl", NS):
        properties = table.find("w:tblPr", NS)
        if properties is None:
            properties = ET.Element(tag("tblPr"))
            table.insert(0, properties)
        for existing in properties.findall("w:tblBorders", NS):
            properties.remove(existing)
        index = next(
            (i for i, child in enumerate(properties) if child.tag in following),
            len(properties),
        )
        properties.insert(index, copy.deepcopy(borders))
    # The explicit table grid also applies to cells with Pandoc's border overrides.
    for cell in body.findall(".//w:tcPr", NS):
        for existing in cell.findall("w:tcBorders", NS):
            cell.remove(existing)


def scrub_output(target: Path, borders: ET.Element) -> None:
    with ZipFile(target) as archive:
        parts = {name: archive.read(name) for name in archive.namelist()}
    for name in ("docProps/app.xml", "docProps/custom.xml"):
        if name in parts:
            parts[name] = sanitize_part(name, parts[name])
    if "docProps/core.xml" in parts:
        root = ET.fromstring(parts["docProps/core.xml"])
        for child in list(root):
            if child.tag.rsplit("}", 1)[-1] not in {
                "title",
                "subject",
                "description",
                "keywords",
            }:
                root.remove(child)
        parts["docProps/core.xml"] = xml_bytes(root)
    settings = ET.fromstring(parts["word/settings.xml"])
    for update in settings.findall("w:updateFields", NS):
        settings.remove(update)
    parts["word/settings.xml"] = xml_bytes(settings)
    body = ET.fromstring(parts["word/document.xml"])
    for field in body.findall(".//w:fldChar", NS):
        if field.get(tag("fldCharType")) == "begin":
            field.set(tag("dirty"), "false")
    apply_table_grid(body, borders)
    parts["word/document.xml"] = xml_bytes(body)
    write_archive(target, parts)


def rasterize(vector: bytes, rasters: dict[bytes, bytes]) -> bytes:
    if vector in rasters:
        return rasters[vector]
    with tempfile.TemporaryDirectory(prefix="svg-fallback-") as directory:
        source, output = Path(directory) / "figure.svg", Path(directory) / "figure.png"
        source.write_bytes(vector)
        helper = Path(__file__).parent.parent / "svg-to-png" / "convert.mjs"
        subprocess.run(
            [
                "node",
                str(helper),
                "--input-file",
                str(source),
                "--output-file",
                str(output),
            ],
            capture_output=True,
            check=True,
        )
        return output.read_bytes()


def add_svg_fallbacks(target: Path, rasters: dict[bytes, bytes]) -> None:
    """Keep SVG in the extension and provide PNG for readers without SVG support."""
    drawing = "http://schemas.openxmlformats.org/drawingml/2006/main"
    relations = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
    package = "http://schemas.openxmlformats.org/package/2006/relationships"
    content_types = "http://schemas.openxmlformats.org/package/2006/content-types"
    with ZipFile(target) as archive:
        parts = {name: archive.read(name) for name in archive.namelist()}
    body = ET.fromstring(parts["word/document.xml"])
    rels = ET.fromstring(parts["word/_rels/document.xml.rels"])
    targets = {rel.get("Id"): rel.get("Target", "") for rel in rels}
    changed = False
    for blip in body.iter(f"{{{drawing}}}blip"):
        identity = blip.get(f"{{{relations}}}embed")
        svg = next(
            (node for node in blip.iter() if node.tag.endswith("}svgBlip")), None
        )
        if svg is not None:
            identity = svg.get(f"{{{relations}}}embed")
        if identity is None:
            continue
        location = targets.get(identity, "")
        if not location.endswith(".svg"):
            continue
        fallback = location[:-4] + "-fallback.png"
        new_id = identity + "Png"
        if "word/" + fallback not in parts:
            parts["word/" + fallback] = rasterize(parts["word/" + location], rasters)
            ET.SubElement(
                rels,
                f"{{{package}}}Relationship",
                {"Id": new_id, "Type": relations + "/image", "Target": fallback},
            )
        blip.set(f"{{{relations}}}embed", new_id)
        changed = True
    for node in body.iter():
        if node.tag.endswith("}cNvPr") and node.get("descr", "").startswith("/"):
            node.set("descr", Path(node.get("descr", "")).name)
    parts["word/document.xml"] = xml_bytes(body)
    if changed:
        types = ET.fromstring(parts["[Content_Types].xml"])
        if not any(entry.get("Extension") == "png" for entry in types):
            ET.SubElement(
                types,
                f"{{{content_types}}}Default",
                {"Extension": "png", "ContentType": "image/png"},
            )
        parts["[Content_Types].xml"] = xml_bytes(types)
        parts["word/document.xml"] = xml_bytes(body)
        parts["word/_rels/document.xml.rels"] = xml_bytes(rels)
    write_archive(target, parts)


def validate_anchors(document: Json) -> None:
    identities: set[str] = set()
    links: list[str] = []

    def visit(value: Json) -> None:
        if isinstance(value, list):
            for child in value:
                visit(child)
        elif isinstance(value, dict):
            kind = value.get("t")
            content: Any = value.get("c")
            if kind == "Header":
                identities.add(content[1][0])
            elif kind in {"RawBlock", "RawInline"} and content[0] == "html":
                identities.update(
                    re.findall(r'<a\b[^>]*\bid=["\']([^"\']+)', content[1], re.I)
                )
            elif kind == "Link" and content[2][0].startswith("#"):
                links.append(unquote(content[2][0][1:]))
            for child in value.values():
                visit(child)

    visit(document)
    missing = set(links) - identities
    if missing:
        raise ValueError("Unknown internal anchors: " + ", ".join(sorted(missing)))


def image_raster(vector: Path) -> dict[bytes, bytes]:
    png = vector.with_suffix(".png")
    if vector.suffix.lower() != ".svg" or not png.is_file():
        return {}
    raster = png.read_bytes()
    if not raster.startswith(b"\x89PNG\r\n\x1a\n"):
        raise ValueError(f"Invalid PNG fallback: {png}")
    return {vector.read_bytes(): raster}


def toc_entries(body: ET.Element) -> list[tuple[str, str]]:
    entries: list[tuple[str, str]] = []
    anchor = ""
    for child in body:
        if child.tag == tag("bookmarkStart"):
            anchor = child.get(tag("name"), "")
        style = child.find("w:pPr/w:pStyle", NS)
        if style is not None and style.get(tag("val")) == "Heading1":
            entries.append((anchor, "".join(child.itertext()).strip()))
    return entries


def cache_toc(target: Path) -> None:
    with ZipFile(target) as archive:
        parts = {name: archive.read(name) for name in archive.namelist()}
    root = ET.fromstring(parts["word/document.xml"])
    container = root.find(".//w:sdtContent", NS)
    body = root.find("w:body", NS)
    if container is None or body is None:
        return
    entries = toc_entries(body)
    field = container.find("w:p[2]", NS)
    if field is None or not entries:
        return
    for parent in field.iter():
        for child in list(parent):
            if child.tag == tag("fldChar") and child.get(tag("fldCharType")) == "end":
                parent.remove(child)
    for index, (anchor, title) in enumerate(entries):
        paragraph = field if index == 0 else ET.SubElement(container, tag("p"))
        properties = ET.Element(tag("pPr"))
        ET.SubElement(properties, tag("pStyle"), {tag("val"): "TOC1"})
        paragraph.insert(0, properties)
        link = ET.SubElement(paragraph, tag("hyperlink"), {tag("anchor"): anchor})
        ET.SubElement(ET.SubElement(link, tag("r")), tag("t")).text = title  # noqa: V101 - ElementTree serializes this attribute.
    ET.SubElement(
        ET.SubElement(paragraph, tag("r")), tag("fldChar"), {tag("fldCharType"): "end"}
    )
    parts["word/document.xml"] = xml_bytes(root)
    styles = ET.fromstring(parts["word/styles.xml"])
    if not any(
        style.get(tag("styleId")) == "TOC1" for style in styles.findall("w:style", NS)
    ):
        style = ET.Element(
            tag("style"), {tag("styleId"): "TOC1", tag("type"): "paragraph"}
        )
        ET.SubElement(style, tag("name"), {tag("val"): "toc 1"})
        ET.SubElement(style, tag("basedOn"), {tag("val"): "Normal"})
        styles.append(style)
    parts["word/styles.xml"] = xml_bytes(styles)
    write_archive(target, parts)


def collect_rasters(value: Json) -> dict[bytes, bytes]:
    result: dict[bytes, bytes] = {}
    if isinstance(value, dict):
        content: Any = value.get("c")
        if value.get("t") == "Image":
            result.update(image_raster(Path(content[2][0])))
        for child in value.values():
            result.update(collect_rasters(child))
    elif isinstance(value, list):
        for child in value:
            result.update(collect_rasters(child))
    return result


def prepare_svg_images(
    document: Json, directory: Path, rasters: dict[bytes, bytes]
) -> None:
    jobs: list[dict[str, str | float]] = []
    replacements: list[tuple[bytes, Path]] = []

    def visit(value: Json) -> None:
        if isinstance(value, list):
            for child in value:
                visit(child)
        elif isinstance(value, dict):
            content: Any = value.get("c")
            if (
                value.get("t") == "Image"
                and Path(content[2][0]).suffix.lower() == ".svg"
            ):
                source = Path(content[2][0])
                data = source.read_bytes()
                target = directory / (hashlib.sha256(data).hexdigest() + ".svg")
                width, height = image_dimensions(source)
                jobs.append(
                    {
                        "source": str(source),
                        "target": str(target),
                        "width": width,
                        "height": height,
                    }
                )
                replacements.append((data, target))
                content[2][0] = str(target)
            for child in value.values():
                visit(child)

    visit(document)
    if jobs:
        helper = Path(__file__).parent.parent / "svg-to-png" / "prepare-docx-svg.mjs"
        subprocess.run(
            ["node", str(helper)], input=json.dumps(jobs).encode(), check=True
        )
        for data, target in replacements:
            if data in rasters:
                rasters[target.read_bytes()] = rasters[data]


def extract_title(document: dict[str, Any]) -> None:
    for index, block in enumerate(document["blocks"]):
        if block.get("t") == "Header" and block["c"][0] == 1:
            document["meta"]["title"] = {"t": "MetaInlines", "c": block["c"][2]}
            document["blocks"].pop(index)
            return


def run_writer(args: list[str], document: dict[str, Any]) -> None:
    writer = subprocess.run(
        args, input=json.dumps(document).encode(), capture_output=True, check=True
    )
    for warning in writer.stderr.decode(errors="replace").splitlines():
        # The SVG fallback is produced below with Chromium rather than librsvg.
        if (
            warning.startswith("[WARNING] Could not convert image")
            and "rsvg-convert" in warning
        ):
            continue
        sys.stderr.write(warning + "\n")


def convert(
    source: Path,
    output: Path,
    template: str,
    reference_path: Path | None,
    with_toc: bool,
) -> None:
    bundled_reference = Path(__file__).with_name(f"{template}-reference.docx")
    reference_file = reference_path or bundled_reference
    if reference_file.resolve() == output.resolve() or (
        output.exists() and reference_file.samefile(output)
    ):
        raise ValueError("Output must not overwrite the reference document")
    reference = sanitized_parts(reference_file)
    if template == "word":
        reference["word/styles.xml"] = word_styles(
            reference["word/styles.xml"], pandoc_reference()["word/styles.xml"]
        )
    borders = table_grid(reference["word/styles.xml"])
    if borders is None and reference_path is not None:
        with ZipFile(bundled_reference) as archive:
            borders = table_grid(archive.read("word/styles.xml"))
    if borders is None:
        raise ValueError("The reference document must define table borders")
    result = subprocess.run(
        ["pandoc", "--from", "gfm+yaml_metadata_block", "--to", "json", str(source)],
        check=True,
        capture_output=True,
    )
    document = json.loads(result.stdout)
    validate_anchors(document)
    blocks = document["blocks"]
    if with_toc and any(
        block.get("t") == "Header"
        and block["c"][0] == 2
        and block["c"][2] == [{"t": "Str", "c": "目次"}]
        for block in blocks
    ):
        raise ValueError(
            "The 目次 heading is generated; remove it or pass --without-toc"
        )
    extract_title(document)
    document = cast(
        dict[str, Any],
        transform(
            document,
            source.parent,
            page_area(reference) if template == "word" else (6, 8),
        ),
    )
    # Markdown comments and attributes are not document metadata.
    document["meta"] = {
        key: value
        for key, value in document["meta"].items()
        if key in {"title", "subtitle"}
    }
    document["meta"]["toc-title"] = {"t": "MetaString", "c": "目次"}
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="reference-docx-") as work:
        rasters = collect_rasters(document)
        prepare_svg_images(document, Path(work), rasters)
        generated = Path(work) / "output.docx"
        args = [
            "pandoc",
            "--from",
            "json",
            "--to",
            "docx",
            "--standalone",
            "--output",
            str(generated),
        ]
        if with_toc:
            args += ["--toc", "--toc-depth=1"]
        if template == "pandoc-word":
            args += ["--no-highlight"]
        ref = Path(work) / "reference.docx"
        write_archive(ref, reference)
        args += ["--reference-doc", str(ref)]
        run_writer(args, document)
        if template == "word":
            apply_word_reference(generated, reference)
        add_svg_fallbacks(generated, rasters)
        if with_toc:
            cache_toc(generated)
        scrub_output(generated, borders)
        output.write_bytes(generated.read_bytes())


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-file", type=Path, required=True)
    parser.add_argument("--output-file", type=Path, required=True)
    parser.add_argument("--template", choices=("pandoc-word", "word"), required=True)
    parser.add_argument("--reference-doc", type=Path)
    parser.add_argument("--without-toc", action="store_true")
    args = parser.parse_args()
    convert(
        args.input_file.resolve(),
        args.output_file.resolve(),
        args.template,
        args.reference_doc,
        not args.without_toc,
    )
    print(
        json.dumps(
            {
                "sourcePath": str(args.input_file),
                "outputPath": str(args.output_file),
                "template": args.template,
            }
        )
    )


if __name__ == "__main__":
    main()
