import { chmodSync, mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const MAX_BYTES = 1048576;
const MAX_DIMENSION = 1024;
const PNG_SIGNATURE = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);

interface ImageMeta {
  format: 'png' | 'jpeg';
  width: number;
  height: number;
  bytes: number;
}

const CRC_TABLE = (() => {
  const table = new Uint32Array(256);
  for (let i = 0; i < 256; i++) {
    let c = i;
    for (let k = 0; k < 8; k++) {
      c = (c & 1) !== 0 ? 0xedb88320 ^ (c >>> 1) : c >>> 1;
    }
    table[i] = c >>> 0;
  }
  return table;
})();

function crc32(slice: Uint8Array): number {
  let c = 0xffffffff;
  for (let i = 0; i < slice.length; i++) {
    c = CRC_TABLE[(c ^ slice[i]!) & 0xff]! ^ (c >>> 8);
  }
  return (c ^ 0xffffffff) >>> 0;
}

function verifyPngIntegrity(buf: Buffer): { width: number; height: number } {
  if (buf.length < 33 || !buf.subarray(0, 8).equals(PNG_SIGNATURE)) {
    throw new Error('entry.png does not begin with a valid PNG signature');
  }
  let offset = 8;
  let width = 0;
  let height = 0;
  let sawIhdr = false;
  let sawIdat = false;
  let sawIend = false;

  while (offset + 12 <= buf.length) {
    const length = buf.readUInt32BE(offset);
    const type = buf.subarray(offset + 4, offset + 8).toString('ascii');
    const dataEnd = offset + 8 + length;
    if (dataEnd + 4 > buf.length) {
      throw new Error(`Truncated PNG chunk ${type} at offset ${offset}`);
    }
    const expectedCrc = buf.readUInt32BE(dataEnd);
    const actualCrc = crc32(buf.subarray(offset + 4, dataEnd));
    if (actualCrc !== expectedCrc) {
      throw new Error(`CRC mismatch in PNG chunk ${type} at offset ${offset}`);
    }
    if (type === 'IHDR') {
      if (length !== 13) throw new Error(`Invalid IHDR length ${length}`);
      width = buf.readUInt32BE(offset + 8);
      height = buf.readUInt32BE(offset + 12);
      sawIhdr = true;
    } else if (type === 'IDAT') {
      sawIdat = true;
    } else if (type === 'IEND') {
      sawIend = true;
      offset = dataEnd + 4;
      break;
    }
    offset = dataEnd + 4;
  }

  if (!sawIhdr || !sawIdat || !sawIend || offset !== buf.length) {
    throw new Error('Incomplete or malformed PNG chunk stream');
  }
  return { width, height };
}

function inspectImage(buf: Buffer): ImageMeta {
  const { width, height } = verifyPngIntegrity(buf);
  return {
    format: 'png',
    width,
    height,
    bytes: buf.length,
  };
}

function validateMeta(meta: ImageMeta): void {
  if (meta.bytes <= 0 || meta.bytes > MAX_BYTES) {
    throw new Error(`Image size ${meta.bytes} bytes exceeds 1 MiB limit (${MAX_BYTES})`);
  }
  if (meta.width < 1 || meta.height < 1 || meta.width > MAX_DIMENSION || meta.height > MAX_DIMENSION) {
    throw new Error(`Image dimensions ${meta.width}x${meta.height} exceed ${MAX_DIMENSION}x${MAX_DIMENSION}`);
  }
}

function main(): void {
  const repoDir = dirname(fileURLToPath(import.meta.url));
  const sourcePath = join(repoDir, 'entry.png');
  const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
  const destPath = join(outDir, 'entry.png');

  const payload = readFileSync(sourcePath);
  const meta = inspectImage(payload);
  validateMeta(meta);

  mkdirSync(outDir, { recursive: true, mode: 0o755 });
  writeFileSync(destPath, payload, { mode: 0o644 });
  try {
    chmodSync(destPath, 0o644);
  } catch {
    // Non-POSIX filesystems ignore chmod bits.
  }
}

main();
