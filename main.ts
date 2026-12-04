// News-image entry (Node 22, standard library only): the image is the
// entry.png beside this file, a one-page newspaper front page for
// Friday 4 December 2026 drawn by draw.py, and this program copies it
// to /output/entry.png. The copy is byte for byte the same every run,
// so the grader's two runs write identical files.
import { copyFileSync, mkdirSync, readFileSync } from "node:fs";
import { join } from "node:path";

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const src = new URL("./entry.png", import.meta.url);
const data = readFileSync(src);
if (data.length < 33 || data[0] !== 0x89 || data[1] !== 0x50) {
  throw new Error("entry.png is not a PNG file");
}
const width = data.readUInt32BE(16);
const height = data.readUInt32BE(20);
if (width > 1024 || height > 1024 || data.length > 1048576) {
  throw new Error(`entry.png is ${width}x${height}, ${data.length} bytes`);
}
mkdirSync(outDir, { recursive: true });
copyFileSync(src, join(outDir, "entry.png"));
console.error(`copied entry.png (${width}x${height}, ${data.length} bytes)`);
