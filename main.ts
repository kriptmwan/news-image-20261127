// main.ts — entry program for news-image-20261127.
// Copies the pre-rendered front page (entry.png, drawn by render.py in this
// session) to the grader output directory. Deterministic: the same bytes
// every run, no network, Node 22 standard library only. The file is read
// from beside this entrypoint, so it works whatever the working directory is.
import { readFileSync, writeFileSync, mkdirSync } from "node:fs";
import { join, dirname } from "node:path";
import { fileURLToPath } from "node:url";

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outDir, { recursive: true });
const here = dirname(fileURLToPath(import.meta.url));
const png = readFileSync(join(here, "entry.png"));
writeFileSync(join(outDir, "entry.png"), png);
