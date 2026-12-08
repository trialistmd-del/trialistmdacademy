import 'server-only';
import type { Store } from './types';
import { JsonStore } from './json';
import { PostgresStore } from './postgres';

let store: Store | null = null;

/** Postgres when DATABASE_URL is set; otherwise a local JSON file (development only). */
export function db(): Store {
  if (store) return store;
  const url = process.env.DATABASE_URL;
  if (url) store = new PostgresStore(url);
  else {
    if (process.env.NODE_ENV === 'production' && process.env.ALLOW_DEV_STORE !== '1') {
      throw new Error('DATABASE_URL is not set. Set it (see README) or ALLOW_DEV_STORE=1 for a local demo.');
    }
    store = new JsonStore();
  }
  return store;
}
export type * from './types';
