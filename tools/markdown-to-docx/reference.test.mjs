import assert from 'node:assert/strict';
import {execFileSync} from 'node:child_process';
import fs from 'node:fs/promises';
import os from 'node:os';
import path from 'node:path';
import test from 'node:test';
import {fileURLToPath} from 'node:url';
import JSZip from 'jszip';
import sharp from 'sharp';

const convert = fileURLToPath(new URL('./convert.mjs', import.meta.url));
const helper = fileURLToPath(new URL('./reference_docx.py', import.meta.url));
const reference = fileURLToPath(new URL('./word-reference.docx', import.meta.url));
const source = '<!-- template note -->\n\n# 文書名\n\n## 章\n\n本文。 <!-- 根拠: PRIVATE-01 -->\n\n[章](#章)\n\n- 項目\n\n| 名称 | 値 |\n| --- | --- |\n| 項目 | 前半<br>後半 |\n\n![図](my%20image.png)\n';
const xmlText = (xml) => [...xml.matchAll(/<w:t[^>]*>(.*?)<\/w:t>/gs)].map(m => m[1]).join('');

for (const mode of ['word', 'pandoc-word']) {
  test(`${mode}: content, native TOC and SVG with a raster fallback survive conversion`, async () => {
    const directory = await fs.mkdtemp(path.join(os.tmpdir(), 'reference-docx-test-'));
    try {
      await fs.writeFile(path.join(directory, 'input.md'), source + '\n行内の `inline`。\n\n```javascript\nconst value = 1;\n```\n');
      await fs.writeFile(path.join(directory, 'my image.svg'), '<svg id="fig" xmlns="http://www.w3.org/2000/svg" width="100%" viewBox="0 0 240 100"><style>#fig .edge {fill:none;stroke:red} #fig text {text-anchor:middle}</style><path class="edge" d="M0 0 L100 50 L200 0"/><text x="120" y="50">Figure</text></svg>');
      execFileSync(process.execPath, [convert, '--input-file', path.join(directory, 'input.md'), '--output-file', path.join(directory, 'out.docx'), '--template', mode]);
      const zip = await JSZip.loadAsync(await fs.readFile(path.join(directory, 'out.docx')));
      assert.match(await zip.file('[Content_Types].xml').async('string'), /<Types xmlns="http:\/\/schemas.openxmlformats.org\/package\/2006\/content-types"/);
      assert.match(await zip.file('word/_rels/document.xml.rels').async('string'), /<Relationships xmlns="http:\/\/schemas.openxmlformats.org\/package\/2006\/relationships"/);
      const body = await zip.file('word/document.xml').async('string');
      assert.ok(xmlText(body).includes('本文。'));
      assert.match(body, /w:val="Title"/);
      assert.ok(!body.includes('template note'));
      assert.ok(xmlText(body).includes('前半後半'));
      assert.ok(xmlText(body).includes('項目'));
      assert.ok(!body.includes('PRIVATE-01'));
      assert.equal((body.match(/w:anchor=/g) ?? []).length, 1);
      assert.match(body, /w:val="TOC1"/);
      assert.match(body, /TOC/);
      assert.match(body, /svgBlip/);
      const vectorName = Object.keys(zip.files).find(name => name.endsWith('.svg'));
      assert.ok(vectorName);
      const vector = await zip.file(vectorName).async('string');
      assert.match(vector, /stroke="(?:rgb\(255, 0, 0\)|red)"/);
      assert.match(vector, /fill="none"/);
      assert.match(vector, /text-anchor="middle"/);
      const extent = /<(?:\w+:)?extent cx="(\d+)" cy="(\d+)"/.exec(body);
      assert.ok(extent && Math.abs(Number(extent[1]) / Number(extent[2]) - 2.4) < 0.01);
      assert.ok(Object.keys(zip.files).some(name => name.endsWith('.png')));
      const metadata = await zip.file('docProps/core.xml').async('string');
      assert.doesNotMatch(metadata, /<(?:dc:creator|cp:lastModifiedBy|dcterms:created|dcterms:modified)[ >]/);
      const application = await zip.file('docProps/app.xml').async('string');
      assert.doesNotMatch(application, /<(?:\w+:)?(?:Company|Manager|Template|HyperlinkBase)[ >]/);
      const styles = await zip.file('word/styles.xml').async('string');
      if (mode === 'word') {
        assert.match(styles, /w:styleId="Heading1"/);
        assert.doesNotMatch(styles, /<w:color/);
        assert.doesNotMatch(body, /<w:shd/);
        const ref = await JSZip.loadAsync(await fs.readFile(reference));
        assert.equal(await zip.file('word/theme/theme1.xml').async('string'), await ref.file('word/theme/theme1.xml').async('string'));
      } else {
        const ref = await JSZip.loadAsync(await fs.readFile(new URL('./pandoc-word-reference.docx', import.meta.url)));
        const referenceStyles = await ref.file('word/styles.xml').async('string');
        for (const [name, font, size] of [
          ['Normal', 'Aptos', 24],
          ['Title', 'Aptos Display', 56],
          ['Subtitle', 'Aptos Display', 28],
          ['Heading1', 'Aptos Display', 32],
          ['Heading2', 'Aptos Display', 28],
          ['Heading3', 'Aptos Display', 24],
          ['Heading4', 'Aptos Display', 24],
          ['Heading5', 'Aptos Display', 22],
          ['Heading6', 'Aptos Display', 22],
          ['VerbatimChar', 'Consolas', 22],
        ]) {
          const pattern = new RegExp(`<w:style\\b[^>]*w:styleId="${name}"[^>]*>[\\s\\S]*?</w:style>`);
          for (const xml of [referenceStyles, styles]) {
            const style = pattern.exec(xml)?.[0] ?? '';
            assert.ok(style.includes(`w:ascii="${font}"`), `${name}: font`);
            assert.ok(style.includes('w:eastAsia="Yu Gothic"'), `${name}: Japanese font`);
            assert.ok(style.includes(`<w:sz w:val="${size}"`), `${name}: size`);
          }
        }
        for (const code of ['inline', 'const value = 1;']) {
          const runs = [...body.matchAll(/<w:r(?:\s[^>]*)?>[\s\S]*?<\/w:r>/g)];
          assert.ok(runs.some(([run]) => run.includes('w:val="VerbatimChar"') && xmlText(run) === code), code);
        }
      }
    } finally { await fs.rm(directory, {recursive: true, force: true}); }
  });
}

test('an explicit reference is preserved and its author metadata is not copied', async () => {
  const directory = await fs.mkdtemp(path.join(os.tmpdir(), 'reference-metadata-test-'));
  try {
    const zip = await JSZip.loadAsync(await fs.readFile(reference));
    zip.file('docProps/core.xml', '<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" xmlns:dc="http://purl.org/dc/elements/1.1/"><dc:creator>Template Owner</dc:creator><cp:lastModifiedBy>Template Editor</cp:lastModifiedBy></cp:coreProperties>');
    const styles = await zip.file('word/styles.xml').async('string');
    zip.file('word/styles.xml', styles.replace('</w:styles>', '<w:style w:type="paragraph" w:styleId="1"><w:name w:val="heading 1"/><w:basedOn w:val="a"/><w:rPr><w:sz w:val="38"/></w:rPr></w:style></w:styles>'));
    const ref = path.join(directory, 'custom.docx');
    await fs.writeFile(ref, await zip.generateAsync({type: 'nodebuffer'}));
    const before = await fs.readFile(ref);
    await fs.writeFile(path.join(directory, 'input.md'), '# 文書名\n\n## 章\n\n本文。\n');
    execFileSync('python3', [helper, '--input-file', path.join(directory, 'input.md'), '--output-file', path.join(directory, 'out.docx'), '--template', 'word', '--reference-doc', ref, '--without-toc']);
    assert.deepEqual(await fs.readFile(ref), before);
    const result = await JSZip.loadAsync(await fs.readFile(path.join(directory, 'out.docx')));
    assert.doesNotMatch(await result.file('word/document.xml').async('string'), /TOC/);
    const resultStyles = await result.file('word/styles.xml').async('string');
    const heading = /<w:style[^>]*w:styleId="Heading1"[\s\S]*?<\/w:style>/.exec(resultStyles)?.[0];
    assert.ok(heading?.includes('w:val="38"'));
    for (const file of Object.values(result.files).filter(file => file.name.endsWith('.xml'))) {
      assert.doesNotMatch(await file.async('string'), /Template Owner|Template Editor/);
    }
  } finally { await fs.rm(directory, {recursive: true, force: true}); }
});

for (const mode of ['word', 'pandoc-word']) {
  test(`${mode}: tall JPEGs keep their proportions within the page`, async () => {
    const directory = await fs.mkdtemp(path.join(os.tmpdir(), 'reference-jpeg-'));
    try {
      await sharp({create: {width: 400, height: 1600, channels: 3, background: 'white'}}).jpeg().toFile(path.join(directory, 'tall.jpg'));
      await fs.writeFile(path.join(directory, 'in.md'), '# Title\n\n## Chapter\n\n![photo](tall.jpg)\n');
      execFileSync(process.execPath, [convert, '--input-file', path.join(directory, 'in.md'), '--output-file', path.join(directory, 'out.docx'), '--template', mode]);
      const zip = await JSZip.loadAsync(await fs.readFile(path.join(directory, 'out.docx')));
      const body = await zip.file('word/document.xml').async('string');
      const extent = /<(?:\w+:)?extent cx="(\d+)" cy="(\d+)"/.exec(body);
      assert.ok(extent && Math.abs(Number(extent[1]) / Number(extent[2]) - 0.25) < 0.01);
      assert.ok(Number(extent[2]) <= 8.2 * 914400);
    } finally { await fs.rm(directory, {recursive: true, force: true}); }
  });
}

test('a hard-linked output cannot overwrite the reference', async () => {
  const directory = await fs.mkdtemp(path.join(os.tmpdir(), 'reference-hardlink-'));
  try {
    const ref = path.join(directory, 'ref.docx'), output = path.join(directory, 'out.docx');
    await fs.copyFile(reference, ref);
    const before = await fs.readFile(ref);
    await fs.link(ref, output);
    await fs.writeFile(path.join(directory, 'in.md'), '# Title\n\nText\n');
    assert.throws(() => execFileSync('python3', [helper, '--input-file', path.join(directory, 'in.md'), '--output-file', output, '--template', 'word', '--reference-doc', ref], {stdio: 'pipe'}));
    assert.deepEqual(await fs.readFile(ref), before);
  } finally { await fs.rm(directory, {recursive: true, force: true}); }
});
