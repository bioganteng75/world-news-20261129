// THE WORLD IN ONE DAY — Sunday 29 November 2026.
// Copy-only entrypoint (Node 22, standard library only): it reads the
// committed entry.png beside this file and writes those exact bytes to
// $MAKEFUN_OUTPUT_DIR (or /output). It never runs compose.py, never
// shells out, and never writes into the repository — the grader runs
// `node /bot/main.ts` from a foreign working directory with /bot
// mounted read-only, so every path here resolves from this file's own
// location, never from the process working directory.
//
// Local rehearsal:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const data = readFileSync(source);

// Gate the bytes before copying: PNG signature plus the 1 MiB cap.
const PNG_SIG = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
if (!data.subarray(0, 8).equals(PNG_SIG)) {
  console.error("main.ts: entry.png is not a PNG (bad signature)");
  process.exit(1);
}
if (data.length > 1048576) {
  console.error(`main.ts: entry.png is ${data.length} bytes (max 1048576)`);
  process.exit(1);
}
// And the pixel cap, read straight from the PNG's IHDR chunk.
const width = data.readUInt32BE(16);
const height = data.readUInt32BE(20);
if (width > 1024 || height > 1024) {
  console.error(`main.ts: entry.png is ${width}x${height} pixels (max 1024x1024)`);
  process.exit(1);
}

copyFileSync(source, join(outDir, "entry.png"));
console.log(`main.ts: copied entry.png (${data.length} bytes) to ${outDir}`);
