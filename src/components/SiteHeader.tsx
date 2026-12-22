import Link from "next/link";
import { PRACTICE } from "@/lib/catalog";

export function SiteHeader() {
  return (
    <header className="border-b border-line">
      <div className="mx-auto flex max-w-5xl items-center justify-between gap-4 px-5 py-4">
        <Link href="/" className="font-serif text-xl tracking-tight text-ink">
          {PRACTICE.name}
        </Link>
        <nav className="flex items-center gap-5 text-sm text-muted">
          <Link href="/#services">Services</Link>
          <Link href="/#travel">USDA travel</Link>
          <Link href="/pay">Pay a balance</Link>
        </nav>
      </div>
    </header>
  );
}
