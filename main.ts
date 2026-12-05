import { copyFileSync, mkdirSync, existsSync } from 'fs';
import { join } from 'path';

function main() {
  const outputDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
  const sourceFile = 'entry.png';
  const targetFile = join(outputDir, 'entry.png');

  if (!existsSync(sourceFile)) {
    console.error(`Source file not found: ${sourceFile}`);
    process.exit(1);
  }

  try {
    if (!existsSync(outputDir)) {
      mkdirSync(outputDir, { recursive: true });
    }
    copyFileSync(sourceFile, targetFile);
    console.log(`Successfully copied ${sourceFile} to ${targetFile}`);
  } catch (err) {
    console.error(`Failed to copy file:`, err);
    process.exit(1);
  }
}

main();
