// News-image entry for make.fun's "Sum up 3 December's world news in one image".
//
// The picture is entry.png beside this file: a 1024x1024 front page of Thursday
// 3 December 2026, drawn procedurally by render.py (kept in this repo) from
// stories verified against Reuters, AP, BBC and Al Jazeera reporting of that
// day. This program's whole job is to copy that picture to /output/entry.png,
// byte for byte, so two runs always write identical bytes and no network is
// touched.
//
// Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { closeSync, copyFileSync, fstatSync, openSync, readSync } from 'node:fs';
import { join } from 'node:path';

const picture = new URL('./entry.png', import.meta.url);
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';

copyFileSync(picture, join(outDir, 'entry.png'));

// Report, on stderr, any gate limit the picture is past, so a local run shows
// a problem before a submission does. The gate's caps for this bounty: the
// file is a whole PNG or JPEG of at most 1 MiB and at most 1024x1024 pixels.
for (const line of gateRefusals(picture, 1_048_576, 1024, 1024)) console.error(line);

/**
 * One line per gate limit the picture at `file` exceeds: its byte size, its
 * pixel size (read from the PNG IHDR or the JPEG frame header), or that it is
 * neither PNG nor JPEG. Empty when the picture is within every limit.
 */
function gateRefusals(file: URL, maxBytes: number, maxW: number, maxH: number): string[] {
  const fd = openSync(file, 'r');
  let bytes = 0;
  let head: Buffer;
  try {
    bytes = fstatSync(fd).size;
    head = Buffer.alloc(Math.min(bytes, 4 * 1024 * 1024));
    head = head.subarray(0, readSync(fd, head, 0, head.length, 0));
  } finally {
    closeSync(fd);
  }
  const size = pictureSize(head);
  const facts = size === null ? `${bytes} bytes` : `${bytes} bytes, ${size.width}x${size.height} pixels`;
  const problems: string[] = [];
  if (bytes > maxBytes) problems.push(`over the ${maxBytes}-byte cap`);
  if (size === null) problems.push('neither a PNG nor a JPEG readable from its first bytes');
  else if (size.width > maxW || size.height > maxH) problems.push(`over the ${maxW}x${maxH} pixel cap`);
  return problems.map((p) => `main.ts: entry.png (${facts}) copied, but the gate would refuse it — ${p}`);
}

/** Width and height from a PNG's IHDR or a JPEG's first frame header, else null. */
function pictureSize(b: Buffer): { width: number; height: number } | null {
  const u16 = (at: number): number => (b[at]! << 8) | b[at + 1]!;
  const u32 = (at: number): number => ((b[at]! << 24) | (b[at + 1]! << 16) | (b[at + 2]! << 8) | b[at + 3]!) >>> 0;
  const pngMagic = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  if (b.length >= 24 && pngMagic.every((v, i) => b[i] === v) && b.toString('latin1', 12, 16) === 'IHDR') {
    return { width: u32(16), height: u32(20) };
  }
  if (b.length < 3 || b[0] !== 0xff || b[1] !== 0xd8 || b[2] !== 0xff) return null;
  let at = 2;
  while (at + 9 <= b.length && b[at] === 0xff) {
    const marker = b[at + 1]!;
    if (marker === 0xff) at += 1;
    else if (marker === 0x01 || (marker >= 0xd0 && marker <= 0xd8)) at += 2;
    else if (marker >= 0xc0 && marker <= 0xcf && marker !== 0xc4 && marker !== 0xc8 && marker !== 0xcc) {
      return { width: u16(at + 7), height: u16(at + 5) };
    } else if (marker === 0xd9 || marker === 0xda) return null;
    else at += 2 + u16(at + 2);
  }
  return null;
}
