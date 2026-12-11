import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import fs from 'node:fs/promises';
import os from 'node:os';
import path from 'node:path';
import test from 'node:test';
import { fileURLToPath } from 'node:url';
import JSZip from 'jszip';
import sharp from 'sharp';

const converter = fileURLToPath(new URL('./convert.mjs', import.meta.url));
const builtinFormats = [
  ['default', []],
  ['pandoc-google-doc', ['--template', 'pandoc-google-doc']],
];
const markdown = `# 空白の確認

説明。 <!-- 根拠: TEST-01 -->

**強調。** <!-- 一つ目 --> <!-- 二つ目 -->

[リンク](https://example.com) <!-- 根拠 -->

Alpha <!-- 内部のコメント --> Beta.

Alpha **bold** [link](https://example.com) omega.

- 項目。 <!-- 根拠 -->

| 項目 | 説明 |
| --- | --- |
| 値 | セル。 <!-- 根拠 --> |
| 改行 | 前半<br>後半。 <!-- 根拠 --> |

前半。  
後半。 <!-- 根拠 -->

Inline \`code \` <!-- 根拠 -->

\`\`\`text
  code  
\`\`\`
`;

const decodeXml = (text) => text.replace(/&(amp|lt|gt|quot|apos);/g, (_, entity) => ({ amp: '&', lt: '<', gt: '>', quot: '"', apos: "'" })[entity]);

for (const [preset, formatArgs] of builtinFormats) {
  test(`${preset}: heading levels match Markdown and the chapter TOC`, async () => {
    const directory = await fs.mkdtemp(path.join(os.tmpdir(), 'docx-headings-'));
    try {
      const source = path.join(directory, 'input.md');
      const output = path.join(directory, 'output.docx');
      await fs.writeFile(source, `---
subtitle: 副題
---
# 文書名

## 章

### 節

#### 小節

##### 項

###### 詳細

# 別の最上位見出し
`);
      execFileSync(process.execPath, [converter, '--input-file', source, '--output-file', output, ...formatArgs]);
      const archive = await JSZip.loadAsync(await fs.readFile(output));
      const xml = await archive.file('word/document.xml').async('string');
      const paragraphs = [...xml.matchAll(/<w:p(?:\s[^>]*)?>(.*?)<\/w:p>/gs)].map((match) => ({
        text: [...match[1].matchAll(/<w:t(?:\s[^>]*)?>(.*?)<\/w:t>/gs)].map((part) => decodeXml(part[1])).join(''),
        style: match[1].match(/<w:pStyle w:val="([^"]+)"/)?.[1],
      }));
      for (const [text, expected] of [
        ['文書名', 'Title'], ['副題', 'Subtitle'], ['目次', 'TOCHeading'],
        ['章', 'Heading2'], ['節', 'Heading3'], ['小節', 'Heading4'],
        ['項', 'Heading5'], ['詳細', 'Heading6'], ['別の最上位見出し', 'Heading1'],
      ]) {
        assert.ok(paragraphs.some((p) => p.text === text && p.style === expected), `${text}: expected ${expected}`);
      }
      assert.equal(paragraphs.filter((p) => p.style === 'Subtitle').length, 1);
      assert.match(xml, /TOC[^<]*\\o &quot;2-2&quot;/);
      assert.deepEqual(paragraphs.filter((p) => p.style === 'TOC2').map((p) => p.text), ['章']);
      const order = paragraphs.map((p) => p.style);
      assert.ok(order.indexOf('Subtitle') < order.indexOf('TOCHeading') && order.indexOf('TOCHeading') < order.indexOf('Heading2'));
      const styles = await archive.file('word/styles.xml').async('string');
      assert.match(styles, /w:styleId="Heading6"[^]*?<w:rFonts[^>]*w:eastAsia="Yu Gothic"/);
      const heading2 = /<w:style\b[^>]*w:styleId="Heading2"[^>]*>[\s\S]*?<\/w:style>/.exec(styles)?.[0] ?? '';
      const [font, size] = preset === 'pandoc-google-doc' ? ['Arial', 32] : ['Aptos Display', 28];
      assert.ok(heading2.includes(`w:ascii="${font}"`));
      assert.ok(heading2.includes(`<w:sz w:val="${size}"`));
      const metadata = await archive.file('docProps/core.xml').async('string');
      assert.doesNotMatch(metadata, /<(?:dc:creator|cp:lastModifiedBy|dcterms:created|dcterms:modified)[ >]/);
      if (preset === 'pandoc-google-doc') {
        const reference = await JSZip.loadAsync(await fs.readFile(new URL('./pandoc-google-doc-reference.docx', import.meta.url)));
        assert.equal(styles, await reference.file('word/styles.xml').async('string'));
      }
    } finally {
      await fs.rm(directory, { recursive: true, force: true });
    }
  });

  test(`${preset}: --without-toc omits the TOC`, async () => {
    const directory = await fs.mkdtemp(path.join(os.tmpdir(), 'docx-toc-'));
    try {
      const source = path.join(directory, 'input.md');
      const output = path.join(directory, 'output.docx');
      await fs.writeFile(source, '# 文書名\n\n## 章\n');
      execFileSync(process.execPath, [converter, '--input-file', source, '--without-toc', '--output-file', output, ...formatArgs]);
      const xml = await (await JSZip.loadAsync(await fs.readFile(output))).file('word/document.xml').async('string');
      assert.ok(!xml.includes('TOCHeading'));
      assert.doesNotMatch(xml, /TOC[^<]*\\o/);
    } finally {
      await fs.rm(directory, { recursive: true, force: true });
    }
  });

  test(`${preset}: a hand-written 目次 chapter is rejected`, async () => {
    const directory = await fs.mkdtemp(path.join(os.tmpdir(), 'docx-toc-'));
    try {
      const source = path.join(directory, 'input.md');
      const output = path.join(directory, 'output.docx');
      await fs.writeFile(source, '# 文書名\n\n## 目次\n\n- [章](#章)\n\n## 章\n');
      assert.throws(
        () => execFileSync(process.execPath, [converter, '--input-file', source, '--output-file', output, ...formatArgs], { stdio: 'pipe' }),
        /The 目次 heading is generated/,
      );
    } finally {
      await fs.rm(directory, { recursive: true, force: true });
    }
  });

  test(`${preset}: comment separators do not become trailing spaces`, async () => {
    const directory = await fs.mkdtemp(path.join(os.tmpdir(), 'docx-whitespace-'));
    try {
      const source = path.join(directory, 'input.md');
      const output = path.join(directory, 'output.docx');
      await fs.writeFile(source, markdown);
      execFileSync(process.execPath, [converter, '--input-file', source, '--output-file', output, ...formatArgs]);
      const archive = await JSZip.loadAsync(await fs.readFile(output));
      const xml = await archive.file('word/document.xml').async('string');
      const paragraphs = [...xml.matchAll(/<w:p(?:\s[^>]*)?>(.*?)<\/w:p>/gs)].map((match) => ({
        text: [...match[1].matchAll(/<w:t(?:\s[^>]*)?>(.*?)<\/w:t>/gs)].map((part) => decodeXml(part[1])).join(''),
        breaks: [...match[1].matchAll(/<w:br\b/g)].length,
      }));
      for (const expected of ['説明。', '強調。', 'リンク', '項目。', 'セル。', '前半後半。']) {
        assert.ok(paragraphs.some(({ text }) => text === expected), `Missing exact paragraph: ${JSON.stringify(expected)}`);
      }
      assert.ok(paragraphs.some(({ text }) => text === 'Alpha  Beta.'));
      assert.ok(paragraphs.some(({ text }) => text === 'Alpha bold link omega.'));
      assert.ok(paragraphs.some(({ text, breaks }) => text === '前半後半。' && breaks === 1));
      assert.ok(paragraphs.some(({ text, breaks }) => text === '前半。後半。' && breaks === 1));
      assert.ok(paragraphs.some(({ text }) => text === 'Inline code '));
      assert.ok(paragraphs.some(({ text }) => text === '  code  '));
      assert.ok(!xml.includes('TEST-01'));
    } finally {
      await fs.rm(directory, { recursive: true, force: true });
    }
  });
}

function bodyBlocks(xml) {
  const body = xml.match(/<w:body>([^]*?)<\/w:body>/)[1];
  const blocks = [];
  let depth = 0;
  let start = 0;
  let tag;
  for (const match of body.matchAll(/<(\/?)([\w:]+)\b[^>]*>/g)) {
    if (match[1]) {
      depth -= 1;
      if (!depth) blocks.push({ tag, xml: body.slice(start, match.index + match[0].length) });
    } else if (!match[0].endsWith('/>')) {
      if (!depth) { start = match.index; tag = match[2]; }
      depth += 1;
    } else if (!depth) {
      blocks.push({ tag: match[2], xml: match[0] });
    }
  }
  return blocks;
}

const textOf = (xml) => [...xml.matchAll(/<w:t(?:\s[^>]*)?>(.*?)<\/w:t>/gs)].map((part) => decodeXml(part[1])).join('');

for (const [preset, formatArgs] of builtinFormats) {
  test(`${preset}: invisible metadata does not add paragraphs or break anchor references`, async () => {
    const directory = await fs.mkdtemp(path.join(os.tmpdir(), 'docx-metadata-'));
    try {
      const source = path.join(directory, 'input.md');
      const output = path.join(directory, 'output.docx');
      await fs.writeFile(source, `# 文書名

[本文](#section-alias)と[表1](#table-1)を参照する。

<a id="section-alias"></a> <!-- 根拠: TEST-01 -->
<a id='another-alias'></a> <!-- 根拠: TEST-02 -->

<!-- コメントだけの行 -->

## 説明

前段。

<a id="table-1"></a>表1−項目 <!-- 根拠: TEST-03 -->

| 項目 | 値 |
| --- | --- |
| 空欄 | |

<a id="after-table"></a> <!-- 根拠: TEST-04 -->

後段。

> <a id="quote-alias"></a> <!-- 根拠: TEST-05 -->
>
> 引用文。

- <!-- リスト内のコメント -->

  項目。

[別名](#another-alias)と[引用](#quote-alias)を参照する。

![画像](image.png)

| 終端 | 値 |
| --- | --- |
| 最後 | 本文 |
`);
      await sharp({ create: { width: 2, height: 2, channels: 3, background: '#000' } }).png().toFile(path.join(directory, 'image.png'));
      execFileSync(process.execPath, [converter, '--input-file', source, '--output-file', output, ...formatArgs, '--without-toc']);
      const archive = await JSZip.loadAsync(await fs.readFile(output));
      const xml = await archive.file('word/document.xml').async('string');
      const blocks = bodyBlocks(xml);
      const paragraphs = blocks.filter((block) => block.tag === 'w:p');
      assert.ok(paragraphs.every((block) => textOf(block.xml).trim() || /<w:drawing\b/.test(block.xml)), 'Metadata or table spacing must not introduce empty body paragraphs');
      assert.deepEqual(blocks.map((block) => block.tag), ['w:p', 'w:p', 'w:p', 'w:p', 'w:p', 'w:tbl', 'w:p', 'w:p', 'w:p', 'w:p', 'w:p', 'w:tbl', 'w:sectPr']);
      const following = blocks[blocks.findIndex((block) => block.tag === 'w:tbl') + 1];
      assert.equal(textOf(following.xml), '後段。');
      assert.match(following.xml, /<w:spacing[^>]*w:before="120"/);
      assert.ok(paragraphs.some((block) => textOf(block.xml) === '項目。' && /<w:numPr>/.test(block.xml)), 'A hidden list paragraph must not consume the bullet');
      for (const cell of xml.matchAll(/<w:tc>([^]*?)<\/w:tc>/g)) assert.match(cell[1], /<w:p[ >\/]/, 'Empty cells still need a Word paragraph');
      assert.equal((xml.match(/<w:drawing\b/g) ?? []).length, 1);
      assert.doesNotMatch(xml, /TEST-0|section-alias|bookmarkStart|w:anchor=/);
      await fs.writeFile(source, '# 文書名\n\n[不明](#does-not-exist)\n');
      assert.throws(() => execFileSync(process.execPath, [converter, '--input-file', source, '--output-file', output, ...formatArgs], { stdio: 'pipe' }), /Unresolved internal links/);
    } finally {
      await fs.rm(directory, { recursive: true, force: true });
    }
  });

  test(`${preset}: distinct adjacent tables retain only their required separator`, async () => {
    const directory = await fs.mkdtemp(path.join(os.tmpdir(), 'docx-tables-'));
    try {
      const source = path.join(directory, 'input.md');
      const output = path.join(directory, 'output.docx');
      await fs.writeFile(source, '# 文書名\n\n| 一つ目 |\n| --- |\n| 値 |\n\n<!-- 表の間のコメント -->\n\n| 二つ目 |\n| --- |\n| 値 |\n');
      execFileSync(process.execPath, [converter, '--input-file', source, '--output-file', output, ...formatArgs]);
      const archive = await JSZip.loadAsync(await fs.readFile(output));
      const blocks = bodyBlocks(await archive.file('word/document.xml').async('string'));
      assert.deepEqual(blocks.map((block) => block.tag), ['w:p', 'w:tbl', 'w:p', 'w:tbl', 'w:sectPr']);
      assert.equal(textOf(blocks[2].xml), '');
      assert.match(blocks[2].xml, /<w:spacing[^>]*w:line="20"[^>]*w:lineRule="exact"/);
    } finally {
      await fs.rm(directory, { recursive: true, force: true });
    }
  });
}

test('rejects SVG images so vector figures are converted to PNG first', async () => {
  const directory = await fs.mkdtemp(path.join(os.tmpdir(), 'docx-svg-'));
  try {
    await fs.writeFile(path.join(directory, 'figure.svg'), '<svg xmlns="http://www.w3.org/2000/svg" width="64" height="32"><path d="M1 1L63 31" stroke="black"/></svg>');
    const source = path.join(directory, 'input.md');
    const output = path.join(directory, 'output.docx');
    await fs.writeFile(source, '# 図\n\n![横長](figure.svg)\n');
    assert.throws(() => execFileSync(process.execPath, [converter, '--input-file', source, '--output-file', output], { stdio: 'pipe' }), /Convert SVG to PNG before embedding: figure\.svg/);
  } finally {
    await fs.rm(directory, { recursive: true, force: true });
  }
});

for (const [preset, formatArgs] of builtinFormats) {
  test(`${preset}: PNG keeps its pixels and only the display size fits the page`, async () => {
    const directory = await fs.mkdtemp(path.join(os.tmpdir(), 'docx-raster-'));
    try {
      const sizes = [[3840, 1920], [1920, 3840], [80, 40]];
      for (const [i, [width, height]] of sizes.entries()) {
        await sharp({ create: { width, height, channels: 3, background: '#fff' } }).png().toFile(path.join(directory, `${i}.png`));
      }
      const source = path.join(directory, 'input.md');
      const output = path.join(directory, 'output.docx');
      await fs.writeFile(source, '# 図\n\n![横長](0.png)\n\n![縦長](1.png)\n\n![小さい画像](2.png)\n');
      execFileSync(process.execPath, [converter, '--input-file', source, '--output-file', output, ...formatArgs]);
      const archive = await JSZip.loadAsync(await fs.readFile(output));
      const xml = await archive.file('word/document.xml').async('string');
      const rels = await archive.file('word/_rels/document.xml.rels').async('string');
      const relationships = new Map([...rels.matchAll(/<Relationship\b([^>]+)\/?\>/g)].map((match) => {
        const attrs = Object.fromEntries([...match[1].matchAll(/(\w+)="([^"]*)"/g)].map((a) => [a[1], a[2]]));
        return [attrs.Id, attrs.Target];
      }));
      const pictures = [...xml.matchAll(/<pic:pic\b[^>]*>([^]*?)<\/pic:pic>/g)].map((m) => m[1]);
      assert.equal(pictures.length, 3);
      // Display sizes in EMU: 590 px wide, 650 px tall, and the original 80x40 px.
      const extents = [/<a:ext cx="5619750" cy="2809875"/, /<a:ext cx="3095625" cy="6191250"/, /<a:ext cx="762000" cy="381000"/];
      for (const [i, picture] of pictures.entries()) {
        assert.doesNotMatch(picture, /asvg:svgBlip/);
        const pngId = picture.match(/<a:blip\b[^>]*r:embed="([^"]+)"/)[1];
        const meta = await sharp(await archive.file('word/' + relationships.get(pngId)).async('nodebuffer')).metadata();
        assert.deepEqual([meta.width, meta.height], sizes[i]);
        assert.match(picture, extents[i]);
      }
    } finally {
      await fs.rm(directory, { recursive: true, force: true });
    }
  });
}

for (const [preset, formatArgs] of builtinFormats) {
  test(`${preset}: code examples keep their content without spacer paragraphs around tables`, async () => {
    const directory = await fs.mkdtemp(path.join(os.tmpdir(), 'docx-code-spacing-'));
    try {
      const source = path.join(directory, 'input.md');
      const output = path.join(directory, 'output.docx');
      await fs.writeFile(source, `# 文書名

| 項目 | 値 |
| --- | --- |
| 空欄 | |

<a id="code-example"></a> <!-- 根拠: TEST-01 -->

\`\`\`text
  first${'  '}

last
\`\`\`

<!-- コードと表の間のコメント -->

| 項目 | 値 |
| --- | --- |
| 終了 | 本文 |

[コード例](#code-example)を参照する。

\`\`\`text
end
\`\`\`
`);
      execFileSync(process.execPath, [converter, '--input-file', source, '--output-file', output, ...formatArgs]);
      const archive = await JSZip.loadAsync(await fs.readFile(output));
      const xml = await archive.file('word/document.xml').async('string');
      const blocks = bodyBlocks(xml);
      const codeStyle = preset === 'pandoc-google-doc' ? /<w:pStyle w:val="SourceCode"/ : /<w:shd\b/;
      const codeLines = blocks.filter((block) => block.tag === 'w:p' && codeStyle.test(block.xml));
      assert.deepEqual(codeLines.map((block) => textOf(block.xml)), ['  first  ', ' ', 'last', 'end']);
      const blankParagraphs = blocks.filter((block) => block.tag === 'w:p' && !textOf(block.xml).trim());
      assert.deepEqual(blankParagraphs, [codeLines[1]], 'Only an empty line in the code may produce an empty body paragraph');
      const firstTable = blocks.findIndex((block) => block.tag === 'w:tbl');
      assert.equal(blocks[firstTable + 1], codeLines[0], 'Metadata after a table must not introduce a paragraph');
      assert.match(codeLines[0].xml, /<w:spacing[^>]*w:before="120"/);
      for (const finalLine of [codeLines[2], codeLines[3]]) {
        assert.match(finalLine.xml, /<w:spacing[^>]*w:after="80"/, 'Separate the code from following content with paragraph formatting');
      }
      const lastTable = blocks.findLastIndex((block) => block.tag === 'w:tbl');
      assert.equal(textOf(blocks[lastTable + 1].xml), 'コード例を参照する。');
      assert.match(blocks[lastTable + 1].xml, /<w:spacing[^>]*w:before="120"/);
      for (const cell of xml.matchAll(/<w:tc>([^]*?)<\/w:tc>/g)) assert.match(cell[1], /<w:p[ >\/]/);
      assert.doesNotMatch(xml, /TEST-01|bookmarkStart|w:anchor=/);
    } finally {
      await fs.rm(directory, { recursive: true, force: true });
    }
  });
}

for (const [preset, formatArgs] of builtinFormats) {
  test(`${preset}: literal text, link formatting, and nested code are kept`, async () => {
    const directory = await fs.mkdtemp(path.join(os.tmpdir(), 'docx-content-'));
    try {
      const source = path.join(directory, 'input.md');
      const output = path.join(directory, 'output.docx');
      await fs.writeFile(source, `# 文書名

## 2 <章の題名>

## 例

## 例

[章](#2-章の題名)、[二つ目](#例-1)、[符号化](#%E4%BE%8B)を参照する。

比較: a < b > c

[**太字**と\`code\`](https://example.com)

1. 手順:

   \`\`\`shell
   echo list
   \`\`\`

> 引用:
>
> \`\`\`text
> echo quote
> \`\`\`
>
> > 入れ子の引用。

![空白を含む名前](my%20image.png)
`);
      await sharp({ create: { width: 2, height: 2, channels: 3, background: '#fff' } }).png().toFile(path.join(directory, 'my image.png'));
      execFileSync(process.execPath, [converter, '--input-file', source, '--output-file', output, ...formatArgs]);
      const archive = await JSZip.loadAsync(await fs.readFile(output));
      const xml = await archive.file('word/document.xml').async('string');
      const paragraphs = bodyBlocks(xml).filter((block) => block.tag === 'w:p');
      const texts = paragraphs.map((block) => textOf(block.xml));
      for (const expected of ['2 <章の題名>', '章、二つ目、符号化を参照する。', '比較: a < b > c', '太字とcode', 'echo list', 'echo quote', '入れ子の引用。']) {
        assert.ok(texts.includes(expected), `Missing exact paragraph: ${JSON.stringify(expected)}`);
      }
      const link = xml.match(/<w:hyperlink\b[^>]*>([^]*?)<\/w:hyperlink>/)[1];
      assert.match(link, /<w:b\/>[^]*?太字/);
      if (preset === 'pandoc-google-doc') {
        assert.match(link, /<w:rStyle w:val="InlineCodeLink"\/>/);
        assert.equal((link.match(/<w:rStyle w:val="Hyperlink"\/>/g) ?? []).length, 2);
      } else {
        assert.match(link, /w:ascii="Consolas"/);
        assert.equal((link.match(/<w:rStyle w:val="Hyperlink"\/>/g) ?? []).length, 3);
      }
      const listCode = paragraphs.find((block) => textOf(block.xml) === 'echo list');
      assert.match(listCode.xml, /<w:ind w:left="400"/);
      assert.match(listCode.xml, preset === 'pandoc-google-doc' ? /<w:pStyle w:val="SourceCode"/ : /<w:shd\b/);
      assert.equal((xml.match(/<w:drawing\b/g) ?? []).length, 1);
      await fs.writeFile(source, '# 文書名\n\n- 項目\n\n  | 表 |\n  | --- |\n  | 値 |\n');
      assert.throws(() => execFileSync(process.execPath, [converter, '--input-file', source, '--output-file', output, ...formatArgs], { stdio: 'pipe' }), /Unsupported Markdown table inside a list/);
    } finally {
      await fs.rm(directory, { recursive: true, force: true });
    }
  });
}

for (const [preset, formatArgs] of builtinFormats) {
  test(`${preset}: traceability comments never reach the document`, async () => {
    const directory = await fs.mkdtemp(path.join(os.tmpdir(), 'docx-comments-'));
    try {
      const source = path.join(directory, 'input.md');
      const output = path.join(directory, 'output.docx');
      await fs.writeFile(source, `# 文書名 <!-- TRACE-01 -->

## 見出し<!-- TRACE-02 -->

説明。<!-- TRACE-03 -->

前<!-- TRACE-04 -->後

複数行 <!-- TRACE-05
続き -->

矢印 <!-- TRACE-06 a -> b -->

- 項目 <!-- TRACE-07 -->

> 引用 <!-- TRACE-08 -->
>
> <!-- TRACE-09 -->

| 表 <!-- TRACE-10 --> | 値 |
| --- | --- |
| セル<!-- TRACE-11 --> | <!-- TRACE-12 --> |

[リンク<!-- TRACE-13 -->](https://example.com)と**強調<!-- TRACE-14 -->**

<!--
TRACE-15
-->
本文
`);
      execFileSync(process.execPath, [converter, '--input-file', source, '--output-file', output, ...formatArgs]);
      const archive = await JSZip.loadAsync(await fs.readFile(output));
      const xml = await archive.file('word/document.xml').async('string');
      assert.doesNotMatch(xml, /TRACE-|&lt;!--|--&gt;/);
      const texts = bodyBlocks(xml).filter((block) => block.tag === 'w:p').map((block) => textOf(block.xml));
      for (const expected of ['見出し', '説明。', '前後', '複数行', '矢印', '項目', '引用', 'リンクと強調', '本文']) {
        assert.ok(texts.includes(expected), `Missing exact paragraph: ${JSON.stringify(expected)}`);
      }
    } finally {
      await fs.rm(directory, { recursive: true, force: true });
    }
  });
}
