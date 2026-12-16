'use client';
import Link from 'next/link';
import { usePathname } from 'next/navigation';
import ToolsMenu from '@/components/ToolsMenu';
import type { ToolMenuGroup } from '@/lib/content';

export default function NavLinks({ isAdmin, toolMenu }: { isAdmin: boolean; toolMenu: ToolMenuGroup[] }) {
  const path = usePathname();
  const links = [
    { href: '/', label: 'Home' },
    { href: '/modules', label: 'Modules' },
    { href: '/library', label: 'Library' },
    { href: '/tools', label: 'Tools' },
    { href: '/search', label: 'Search' },
    { href: '/verify', label: 'Verify' },
    ...(isAdmin ? [{ href: '/admin', label: 'Admin' }] : []),
  ];
  const active = (href: string) => (href === '/' ? path === '/' : path === href || path.startsWith(href + '/'));
  return (
    <ul>
      {links.map(l => l.href === '/tools'
        ? <ToolsMenu key={l.href} groups={toolMenu} active={active('/tools')} />
        : <li key={l.href}><Link href={l.href} aria-current={active(l.href) ? 'page' : undefined}>{l.label}</Link></li>)}
    </ul>
  );
}
