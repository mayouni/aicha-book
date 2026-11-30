// Measures the last line of every text block of the built reader, as the Zayn design system's check K11 BALANCE reads
// it: a block that wraps ends on a line at least a third as long as its widest, a title of four words or more never
// ends on one word alone, and no line of a title holds the end of one sentence and the start of the next
// (the author, 30 November 2026, on the subtitle of this book, which ended on the word "agents" alone).
//   node tools/balance_measure.mjs [slug ...]        from the book's root, after the build
// It opens en/index.html in a headless browser, at six window widths, on the opening view (the contents as a list, then
// as cards) and on every page, and prints each title that ends on one word or on a short line. The other blocks are
// counted (a paragraph that ends on one word alone), and listed with BALANCE_ALL=1. The exit code is the number of titles found from 820 pixels up.
// It then presses the reading-size buttons and names every kind of text that does not follow them; each one adds to the exit code.
// READER=<file> reads another built reader, and OPENING=1 reads the opening view alone.
// The browser is the one the variable CHROME names, or the first of the usual places where one is installed.
import { spawn } from "node:child_process";
import { existsSync, mkdtempSync, readFileSync, rmSync } from "node:fs";
import { tmpdir } from "node:os";
import { join, resolve } from "node:path";
import { pathToFileURL } from "node:url";

const READER = resolve(process.env.READER || join("en", "index.html"));       // READER names another built reader
const USUAL = ["C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe", "C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe",
  "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "/usr/bin/google-chrome", "/usr/bin/chromium"];
const CHROME = process.env.CHROME || USUAL.find(p => existsSync(p));
if (!CHROME) { console.error("no browser found: name one in the variable CHROME"); process.exit(254); }
const PORT = 9352;
const asked = process.argv.slice(2);
const slugs = asked.length ? asked : [...readFileSync(READER, "utf8").matchAll(/<article class="chapter-page" id="page-[^"]*" data-slug="([^"]*)"/g)].map(m => m[1]);
const widths = [390, 820, 1280, 1440, 1617, 1920];

const dir = mkdtempSync(join(tmpdir(), "book-balance-"));
const chrome = spawn(CHROME, ["--headless=new", "--disable-gpu", `--remote-debugging-port=${PORT}`, `--user-data-dir=${dir}`, "about:blank"], { stdio: "ignore" });
const sleep = ms => new Promise(r => setTimeout(r, ms));
let target;
for (let k = 0; k < 40 && !target; k++) {
  await sleep(250);
  try { target = (await (await fetch(`http://127.0.0.1:${PORT}/json`)).json()).find(t => t.type === "page"); } catch { }
}
const ws = new WebSocket(target.webSocketDebuggerUrl);
await new Promise(r => ws.addEventListener("open", r));
let id = 0;
const waiting = new Map();
ws.addEventListener("message", e => { const m = JSON.parse(e.data); if (m.id && waiting.has(m.id)) { waiting.get(m.id)(m.result); waiting.delete(m.id); } });
const send = (method, params = {}) => new Promise(r => { waiting.set(++id, r); ws.send(JSON.stringify({ id, method, params })); });
await send("Page.enable");

// in the page: each block's words are placed on their lines, and a block that wraps reports its last line
const probe = `(async () => {
  await document.fonts.ready;
  const TITLES = ".hero-title, .hero-subtitle, .hero-tagline, .hero-series, .ch-title, .ch-eyebrow, .subsection-h, .card-title, .overview-contents h2, .ce-part, .ce-title, .ce-says, .ce-say, .plate-h, .sl-text, .sidebar-book-title";
  const CELLS = "th, td";
  const OTHERS = ".chapter-page p, .chapter-page li, .chapter-page blockquote, .chapter-page figcaption, .card-preview, .stage";
  const found = [];
  const seen = new Set();
  const read = (el, kind) => {
    if (seen.has(el) || !el.getClientRects().length || el.closest("pre, .plate-body, .lightbox")) return;
    seen.add(el);
    const lines = new Map();
    const cut = [];
    const walker = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
    for (let n = walker.nextNode(); n; n = walker.nextNode()) {
      if (n.parentElement.closest("pre")) continue;
      for (const m of n.nodeValue.matchAll(/\\S+/g)) {
        const r = document.createRange();
        r.setStart(n, m.index); r.setEnd(n, m.index + m[0].length);
        const b = r.getClientRects()[0];
        if (!b || !b.width) continue;
        // a word that the browser cut in two lines between two letters (a file's name in a narrow cell); a break after
        // a hyphen or a mark is an ordinary line break and is not counted
        const parts = [...r.getClientRects()].filter(x => x.width);
        if (parts.length > 1 && Math.abs(parts[parts.length - 1].top - parts[0].top) > b.height * .6) {
          let before = null, inside = false;
          for (let i = 0; i < m[0].length; i++) {
            const c = document.createRange();
            c.setStart(n, m.index + i); c.setEnd(n, m.index + i + 1);
            const at = c.getClientRects()[0];
            if (!at) continue;
            if (before !== null && Math.abs(at.top - before) > b.height * .6 && /[\\p{L}\\p{N}]/u.test(m[0][i]) && /[\\p{L}\\p{N}]/u.test(m[0][i - 1])) inside = true;
            before = at.top;
          }
          if (inside) cut.push(m[0]);
        }
        const key = [...lines.keys()].find(k => Math.abs(k - b.top) < b.height * .6);
        const line = lines.get(key ?? b.top) || { left: b.left, right: b.right, words: [] };
        line.left = Math.min(line.left, b.left); line.right = Math.max(line.right, b.right); line.words.push(m[0]);
        lines.set(key ?? b.top, line);
      }
    }
    const rows = [...lines.entries()].sort((a, b) => a[0] - b[0]).map(e => e[1]);
    if (cut.length) found.push({ kind: 'cut', tag: el.tagName.toLowerCase() + (el.className ? '.' + String(el.className).split(' ')[0] : ''), lines: rows.length,
      last: cut[0], text: el.textContent.trim().replace(/\\s+/g, ' ').slice(0, 70) });
    if (rows.length < 2) return;
    const last = rows[rows.length - 1], widest = Math.max(...rows.map(r => r.right - r.left));
    const lone = last.words.length === 1, short = (last.right - last.left) < widest / 3;
    const words = rows.reduce((n, r) => n + r.words.length, 0);
    // a title: K11's short last line; one word alone where another break exists (four words or more); a line that holds
    // the end of one sentence and the start of the next
    const crossed = kind === 'title' && rows.some(r => r.words.slice(0, -1).some(w => /[.!?]$/.test(w)));
    if (kind === 'title' ? (short || crossed || (lone && words > 3)) : (kind === 'cell' ? lone && short : lone))
      found.push({ kind, lone, short, crossed, tag: el.tagName.toLowerCase() + (el.className ? '.' + String(el.className).split(' ')[0] : ''), lines: rows.length,
        last: last.words.join(' '), text: el.textContent.trim().replace(/\\s+/g, ' ').slice(0, 70) });
  };
  document.querySelectorAll(TITLES).forEach(el => read(el, 'title'));
  document.querySelectorAll(CELLS).forEach(el => read(el, 'cell'));
  document.querySelectorAll(OTHERS).forEach(el => read(el, ''));
  return JSON.stringify(found);
})()`;

let titles = 0;
const others = {};
const url = pathToFileURL(READER).href;
for (const width of widths) {
  await send("Emulation.setDeviceMetricsOverride", { width, height: 900, deviceScaleFactor: 1, mobile: width < 700 });
  await send("Page.navigate", { url });
  await sleep(1500);
  let count = 0, blocks = 0, cells = 0, cuts = 0;
  const once = new Set();
  const views = [["the contents, as a list", "document.body.classList.add('vm-list'); location.hash = ''"],
                 ["the contents, as cards", "document.body.classList.remove('vm-list'); location.hash = ''"],
                 ...slugs.map(s => [s, `location.hash = ${JSON.stringify(s)}`])];
  for (const [name, go] of (asked.length ? views.slice(2) : process.env.OPENING ? views.slice(0, 2) : views)) {
    await send("Runtime.evaluate", { expression: go });
    await sleep(180);
    const found = JSON.parse((await send("Runtime.evaluate", { expression: probe, awaitPromise: true, returnByValue: true })).result.value);
    for (const f of found) {
      const key = `${f.tag}|${f.text}|${f.last}`;          // the side list is on every page: each of its lines is counted once
      if (once.has(key)) continue;
      once.add(key);
      const line = `  ${width}  ${name}: <${f.tag}> "${f.text}" ends on "${f.last}" (${f.lines} lines${f.short ? ", a short line" : ""}${f.crossed ? ", a line crosses two sentences" : ""})`;
      if (f.kind === 'cut') { cuts++; console.log(`  ${width}  ${name}: <${f.tag}> "${f.text}": the word "${f.last}" is cut in two lines`); }
      else if (f.kind === 'title') { count++; console.log(line); }
      else if (f.kind === 'cell') { cells++; if (process.env.BALANCE_ALL) console.log(line); }
      else { blocks++; if (process.env.BALANCE_ALL) console.log(line); }
    }
  }
  if (width >= 820) titles += count + cuts;
  others[width] = [count, blocks, cells, cuts];
  console.log(`${width}: titles that end on one word or a short line: ${count}; paragraphs that end on one word: ${blocks}; table cells that end on one short word: ${cells}; words cut in two lines: ${cuts}`);
}
console.log("titles, paragraphs, table cells and cut words at each width:", JSON.stringify(others));
// The reading-size buttons (the author, 30 November 2026: "the font sizing buttons no longer work"): pressed once, the
// larger one must enlarge every kind of text of the reader, on the opening view and inside a chapter.
const sizes = `(() => {
  const ALL = ".hero-title, .hero-subtitle, .hero-tagline, .hero-series, .hero-author, .ch-title, .ch-eyebrow, .subsection-h, .card-title, .card-preview, .card-words, .overview-contents h2, .ce-part, .ce-title, .ce-says, .ce-say, .ce-num, .plate-h, .sl-text, .sb-part, .sidebar-book-title, th, td, .chapter-page p, .chapter-page li, .chapter-page figcaption, .stage";
  return JSON.stringify([...document.querySelectorAll(ALL)].filter(el => el.getClientRects().length)
    .map(el => [el.tagName.toLowerCase() + (el.className ? '.' + String(el.className).split(' ')[0] : ''), parseFloat(getComputedStyle(el).fontSize)]));
})()`;
await send("Emulation.setDeviceMetricsOverride", { width: 1280, height: 900, deviceScaleFactor: 1, mobile: false });
await send("Page.navigate", { url });
await sleep(1500);
const stuck = new Map();
const sample = slugs[Math.min(7, slugs.length - 1)];
for (const [name, go] of [["the contents, as a list", "document.body.classList.add('vm-list'); location.hash = ''"],
                          ["the contents, as cards", "document.body.classList.remove('vm-list'); location.hash = ''"],
                          [sample, `location.hash = ${JSON.stringify(sample)}`]]) {
  await send("Runtime.evaluate", { expression: go });
  await sleep(250);
  const before = JSON.parse((await send("Runtime.evaluate", { expression: sizes, returnByValue: true })).result.value);
  await send("Runtime.evaluate", { expression: "document.getElementById('btnFontUp').click()" });
  await sleep(150);
  const after = JSON.parse((await send("Runtime.evaluate", { expression: sizes, returnByValue: true })).result.value);
  await send("Runtime.evaluate", { expression: "document.getElementById('btnFontDown').click()" });
  await sleep(100);
  before.forEach((b, k) => {
    if (!after[k] || after[k][1] > b[1]) return;
    const what = `${name}: <${b[0]}> stays at ${b[1]}px`;
    stuck.set(what, (stuck.get(what) || 0) + 1);
  });
}
for (const [what, n] of stuck) console.log(`  the size buttons  ${what} (${n} of them)`);
console.log(`the reading-size buttons: kinds of text that do not follow them: ${stuck.size}`);
ws.close();
chrome.kill();
await sleep(300);
try { rmSync(dir, { recursive: true, force: true }); } catch { }
process.exit(Math.min(titles + stuck.size, 250));
