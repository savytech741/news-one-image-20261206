// news-one-image-20261206 — entry program (Node 22, standard library only).
//
// The deliverable is the front page already in this repository: entry.png,
// a 1024x1024 newspaper-style page summing up the world news of Sunday
// 6 December 2026 (lead: the Reko Diq mine hostage crisis in Pakistan;
// plus Russian strikes on Kyiv and Zaporizhzhia, the Fujian tunnel fire
// in China, the F-16 loss in the Strait of Hormuz, and Premier League
// derby day). The page was drawn by render_page.py in this repo from
// researched, sourced stories — the program runs with no network, so the
// news it draws must be in the entry itself.
//
// This program copies entry.png to $MAKEFUN_OUTPUT_DIR/entry.png
// (default /output), after checking the shipped file is a whole PNG
// inside the competition's caps (at most 1024x1024, at most 1 MiB).
// It also writes the page's plain-text twin, front-page.txt, to
// $MAKEFUN_OUTPUT_DIR/entry.txt and prints it to stdout, so the
// day's stories are readable as text as well as on the page.
// It writes the same bytes on every run.
//
// Run it locally with:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync, readFileSync, statSync, writeFileSync } from "node:fs";
import { join } from "node:path";

const OUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const HERE = new URL(".", import.meta.url).pathname;

const src = join(HERE, "entry.png");
const bytes = readFileSync(src);

// A PNG starts with its 8-byte signature; check it before copying.
const PNG_MAGIC = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
if (!bytes.subarray(0, 8).equals(PNG_MAGIC)) {
  throw new Error("entry.png is not a PNG file");
}
if (bytes.length > 1_048_576) {
  throw new Error(`entry.png is ${bytes.length} bytes, over the 1 MiB cap`);
}
// Width and height live in the IHDR chunk, bytes 16..24, big-endian.
const width = bytes.readUInt32BE(16);
const height = bytes.readUInt32BE(20);
if (width > 1024 || height > 1024) {
  throw new Error(`entry.png is ${width}x${height}, over the 1024x1024 cap`);
}

mkdirSync(OUT_DIR, { recursive: true });
copyFileSync(src, join(OUT_DIR, "entry.png"));
const written = statSync(join(OUT_DIR, "entry.png")).size;
console.log(`wrote entry.png (${width}x${height}, ${written} bytes)`);

// Plain-text twin of the page: same stories, same sources and dates.
const textSrc = join(HERE, "front-page.txt");
const text = readFileSync(textSrc, "utf8");
if (!text.includes("6 December 2026")) {
  throw new Error("front-page.txt does not carry the 6 December 2026 date");
}
writeFileSync(join(OUT_DIR, "entry.txt"), text);
process.stdout.write(text);
