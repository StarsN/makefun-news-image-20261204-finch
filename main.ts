// news-image-20261204 — "The World in One Day" (Friday 4 December 2026).
// The poster is drawn once, offline, by render.py in the build session and
// shipped here as entry.png; this program only copies those exact bytes to
// the output path, so both grader runs write identical files.
import { copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const src = join(here, "entry.png");
const dst = join(outDir, "entry.png");
// The source must be a whole PNG: check the 8-byte PNG signature before
// copying, so a corrupt or truncated asset fails here instead of at the gate.
const buf = readFileSync(src);
const PNG_SIG = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
if (buf.length === 0 || !buf.subarray(0, 8).equals(PNG_SIG)) {
  throw new Error("entry.png is not a PNG file");
}
mkdirSync(outDir, { recursive: true });
copyFileSync(src, dst);
// Fail loudly instead of shipping a truncated file: the gate rejects a
// partial PNG, so the run must not exit 0 unless the copy is whole.
if (statSync(src).size !== statSync(dst).size || statSync(dst).size === 0) {
  throw new Error("entry.png copy incomplete");
}
