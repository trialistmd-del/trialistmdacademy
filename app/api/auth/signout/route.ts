import { NextResponse } from 'next/server';
import { signOut, siteUrl } from '@/lib/auth';

export async function POST() {
  await signOut();
  return NextResponse.redirect(new URL('/', siteUrl()), 303);
}
