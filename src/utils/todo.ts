/**
 * Helper to detect unfinished [TODO] or [DRAFT] markers so pages
 * show them visibly in `astro dev` and omit unfinished sections in production builds.
 */
export function isTodo(value: string | undefined | null): boolean {
  if (!value) return true;
  const trimmed = value.trim();
  return trimmed.includes('[TODO') || trimmed.includes('[DRAFT');
}

export function isProd(): boolean {
  return import.meta.env.PROD;
}

/**
 * In production, returns true only if the content is finalized (no [TODO] or [DRAFT] marker).
 * In development, returns true so the author can see what still needs filling in.
 */
export function shouldDisplay(value: string | undefined | null): boolean {
  if (isProd()) return !isTodo(value);
  return Boolean(value && value.trim().length > 0);
}
