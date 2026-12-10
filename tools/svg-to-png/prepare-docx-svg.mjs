import fs from 'node:fs/promises';
import {pathToFileURL} from 'node:url';
import puppeteer from 'puppeteer';

// Resolve CSS before embedding: Office SVG readers do not apply all selectors.
const chunks = [];
for await (const chunk of process.stdin) chunks.push(chunk);
const jobs = JSON.parse(Buffer.concat(chunks).toString('utf8'));
const browser = await puppeteer.launch({headless: 'shell', args: ['--disable-lcd-text']});
try {
  for (const {source, target, width, height} of jobs) {
    const page = await browser.newPage();
    await page.goto(pathToFileURL(source).href, {waitUntil: 'load'});
    const svg = await page.evaluate(async ({width, height}) => {
      await document.fonts.ready;
      const root = document.documentElement;
      if (!(root instanceof SVGSVGElement)) throw new Error('Input must be SVG');
      const properties = ['fill', 'fill-opacity', 'fill-rule', 'stroke', 'stroke-width', 'stroke-opacity', 'stroke-linecap', 'stroke-linejoin', 'stroke-dasharray', 'stroke-dashoffset', 'font-family', 'font-size', 'font-style', 'font-weight', 'font-stretch', 'letter-spacing', 'word-spacing', 'text-anchor', 'dominant-baseline', 'opacity', 'visibility', 'marker-start', 'marker-mid', 'marker-end', 'display', 'clip-path', 'clip-rule', 'mask', 'filter', 'stop-color', 'stop-opacity', 'flood-color', 'flood-opacity', 'vector-effect', 'shape-rendering', 'text-rendering', 'image-rendering'];
      const elements = [root, ...root.querySelectorAll('*')];
      const styles = elements.map(element => {
        const computed = getComputedStyle(element);
        return properties.map(name => [name, computed.getPropertyValue(name).replace(/url\(["']?[^)#]*#([^"')]+)["']?\)/g, 'url(#$1)')]);
      });
      elements.forEach((element, index) => {
        for (const [name, value] of styles[index]) {
          if (value) element.setAttribute(name, value);
          element.style?.removeProperty(name);
        }
      });
      root.querySelectorAll('style').forEach(style => style.remove());
      root.setAttribute('width', String(width));
      root.setAttribute('height', String(height));
      return new XMLSerializer().serializeToString(root);
    }, {width, height});
    await fs.writeFile(target, svg);
    await page.close();
  }
} finally {
  await browser.close();
}
