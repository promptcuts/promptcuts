// Loads every prompt file in src/content/prompts.
// A prompt appears on the site only when its publishDate has arrived.
const modules = import.meta.glob('../content/prompts/*.json', { eager: true });

const all = Object.values(modules)
  .map((m) => m.default ?? m)
  .sort((a, b) => a.number.localeCompare(b.number));

const today = new Date().toISOString().slice(0, 10);

export const prompts = all.filter((p) => p.publishDate <= today);
