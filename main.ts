import { copyFileSync, mkdirSync, existsSync, chmodSync } from 'fs';
import { join } from 'path';

// Copy the deliverable to the grader's output dir. The grader runs with cwd=/,
// so all paths must be absolute: bot dir via MAKEFUN_BOT_DIR (default /bot),
// output via MAKEFUN_OUTPUT_DIR (default /output). No network needed.
function main() {
  const botDir = process.env.MAKEFUN_BOT_DIR ?? '/bot';
  const outputDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
  const sourceFile = join(botDir, 'entry.png');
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
    // The bot dir is mounted read-only (files 0444); the output file must be
    // mode 0644 per the grader's rules.
    chmodSync(targetFile, 0o644);
    console.log(`Successfully copied ${sourceFile} to ${targetFile}`);
  } catch (err) {
    console.error(`Failed to copy file:`, err);
    process.exit(1);
  }
}

main();
