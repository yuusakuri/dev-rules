import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import fs from 'node:fs/promises';
import os from 'node:os';
import path from 'node:path';
import test from 'node:test';
import { fileURLToPath } from 'node:url';
import sharp from 'sharp';

const converter = fileURLToPath(new URL('./convert.mjs', import.meta.url));
const inspect = `
import json, sys, xml.etree.ElementTree as E
from zipfile import ZipFile
W='http://schemas.openxmlformats.org/wordprocessingml/2006/main'
ns={'w':W,'wp':'http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing'}
with ZipFile(sys.argv[1]) as z:
    roots={n:E.fromstring(z.read(n)) for n in z.namelist() if n.endswith(('.xml','.rels'))}
    body=roots['word/document.xml']
    section=body.find('w:body/w:sectPr',ns)
    print(json.dumps({
        'section':[n.tag.rsplit('}',1)[-1] for n in section],
        'headingProperties':[[n.tag.rsplit('}',1)[-1] for n in p] for p in roots['word/styles.xml'].findall('w:style/w:pPr',ns) if p.find('w:outlineLvl',ns) is not None],
        'autoUpdates':[n.get('{'+W+'}val','true') for n in roots['word/settings.xml'].findall('w:updateFields',ns)],
        'dirtyFields':[n.get('{'+W+'}dirty','false') for n in body.findall('.//w:fldChar',ns)],
        'fields':[n.text for n in body.findall('.//w:instrText',ns)],
        'headers':[n.get('{'+W+'}val','on') for n in body.findall('.//w:tblHeader',ns)],
        'tableBorders':[
            {edge.tag.rsplit('}',1)[-1]: [edge.get('{'+W+'}val'), edge.get('{'+W+'}sz')]
             for edge in table.findall('w:tblPr/w:tblBorders/*',ns)}
            for table in body.findall('.//w:tbl',ns)
        ],
        'cellBorderOverrides':len(body.findall('.//w:tcBorders',ns)),
        'shading':[n.get('{'+W+'}val') for n in body.findall('.//w:shd',ns)],
        'drawingIds':[n.get('id') for n in body.findall('.//wp:docPr',ns)],
        'externalResources':[n.get('Target') for name,r in roots.items() if name.endswith('.rels') for n in r if n.get('TargetMode')=='External' and not n.get('Type','').endswith('/hyperlink')],
    }))
`;

for (const mode of ['builtin', 'word', 'pandoc-word', 'pandoc-google-doc']) {
  test(`${mode}: Office settings, properties and embedded images are valid`, async () => {
    const dir = await fs.mkdtemp(path.join(os.tmpdir(), 'docx-office-'));
    try {
      const source = path.join(dir, 'in.md'), output = path.join(dir, 'out.docx');
      await sharp({create: {width: 24, height: 12, channels: 3, background: 'white'}}).png().toFile(path.join(dir, 'figure.png'));
      await fs.writeFile(source, '# 文書\n\n## 章\n\n### 節\n\n| 項目 | 値 |\n| --- | --- |\n| A | B |\n\n```text\ncode\n```\n\n![図1](figure.png)\n\n![図2](figure.png)\n\n[公式資料](https://example.com)\n');
      const args = [converter, '--input-file', source, '--output-file', output];
      if (mode !== 'builtin') args.push('--template', mode);
      execFileSync(process.execPath, args, {stdio: 'pipe'});
      const doc = JSON.parse(execFileSync('python3', ['-c', inspect, output], {encoding: 'utf8'}));
      assert.ok(doc.autoUpdates.every(value => ['false', '0', 'off'].includes(value)));
      assert.ok(doc.dirtyFields.every(value => ['false', '0', 'off'].includes(value)));
      assert.ok(doc.fields.some(value => value.trim().startsWith('TOC ')));
      assert.ok(doc.fields.every(value => value.trim().startsWith('TOC ')));
      assert.deepEqual(doc.externalResources, []);
      assert.ok(doc.headers.length > 0 && doc.headers.every(value => ['on', '1', 'true'].includes(value)));
      const borders = Object.fromEntries(
        ['top', 'bottom', 'left', 'right', 'insideH', 'insideV'].map(edge => [edge, ['single', '4']]),
      );
      assert.deepEqual(doc.tableBorders, [borders]);
      assert.equal(doc.cellBorderOverrides, 0);
      assert.ok(doc.shading.every(value => value === 'clear'));
      assert.equal(doc.drawingIds.length, 2);
      assert.equal(new Set(doc.drawingIds).size, 2);
      for (const properties of doc.headingProperties) {
        if (properties.includes('keepNext')) assert.ok(properties.indexOf('keepNext') < properties.indexOf('outlineLvl'));
      }
      for (const [first, second] of [['pgSz', 'pgMar'], ['pgMar', 'cols'], ['cols', 'docGrid']]) {
        if (doc.section.includes(first) && doc.section.includes(second)) assert.ok(doc.section.indexOf(first) < doc.section.indexOf(second));
      }
    } finally { await fs.rm(dir, {recursive: true, force: true}); }
  });
}

for (const mode of ['word', 'pandoc-word']) {
  test(`${mode}: an empty TOC does not request a field refresh`, async () => {
    const dir = await fs.mkdtemp(path.join(os.tmpdir(), 'docx-empty-toc-'));
    try {
      const source = path.join(dir, 'in.md'), output = path.join(dir, 'out.docx');
      await fs.writeFile(source, '# 文書\n\n本文。\n');
      execFileSync(process.execPath, [converter, '--input-file', source, '--output-file', output, '--template', mode], {stdio: 'pipe'});
      const doc = JSON.parse(execFileSync('python3', ['-c', inspect, output], {encoding: 'utf8'}));
      assert.deepEqual(doc.autoUpdates, []);
      assert.ok(doc.dirtyFields.every(value => ['false', '0', 'off'].includes(value)));
    } finally { await fs.rm(dir, {recursive: true, force: true}); }
  });
}
