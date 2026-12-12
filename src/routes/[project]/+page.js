import { error } from '@sveltejs/kit';

// This catch-all used to answer every unknown one-segment URL (/zzz, /sitemap.xml, /projects) with an old copy of
// a case page and a 200, so search engines saw endless duplicates. No link on the site points here: every unknown
// slug is a 404. The real case pages have their own routes.
export function load() {
  error(404, 'Not found');
}
