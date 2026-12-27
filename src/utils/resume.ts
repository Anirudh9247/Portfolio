import { existsSync } from 'node:fs';
import { resolve } from 'node:path';

export const RESUME_PUBLIC_PATH = '/resume.pdf';

/**
 * Checks at build time whether public/resume.pdf exists.
 * Prevents rendering a broken download link before the user adds the file.
 */
export function hasResumePdf(): boolean {
  return existsSync(resolve(process.cwd(), 'public', 'resume.pdf'));
}
