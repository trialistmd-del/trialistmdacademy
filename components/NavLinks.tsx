'use client';
import Link from 'next/link';
import { usePathname } from 'next/navigation';

export default function NavLinks({ isAdmin }: { isAdmin: boolean }) {
  const path = usePathname();
  const links = [
    { href: '/', label: 'Home' },
    { href: '/modules', label: 'Modules' },
    { href: '/library', label: 'Library' },
    { href: '/tools', label: 'Tools' },
    { href: '/verify', label: 'Verify' },
    ...(isAdmin ? [{ href: '/admin', label: 'Admin' }] : []),
  ];
  const active = (href: string) => (href === '/' ? path === '/' : path === href || path.startsWith(href + '/'));
  return (
    <ul>
      {links.map(l => (
        <li key={l.href}><Link href={l.href} aria-current={active(l.href) ? 'page' : undefined}>{l.label}</Link></li>
      ))}
    </ul>
  );
}
